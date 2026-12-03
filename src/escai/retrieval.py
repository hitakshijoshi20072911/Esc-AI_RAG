from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any

import faiss
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder, SentenceTransformer

from escai.settings import Settings
from escai.retrieval_utils import minmax, mmr_select, reciprocal_rank_fusion, tokenize

TYPE_PRIMARY = {
    "INTREP": "intelligence",
    "SITREP": "operations",
    "CASREP": "casualty_medical",
    "MEDIA": "public_affairs",
}
TYPE_RELATED = {
    "INTREP": {"intelligence", "operations", "joint_operations", "wargaming"},
    "SITREP": {"operations", "intelligence", "joint_operations", "wargaming"},
    "CASREP": {"casualty_medical", "operations", "joint_operations"},
    "MEDIA": {"public_affairs", "operations", "joint_operations"},
}
TYPE_FORBIDDEN = {
    "INTREP": {"casualty_medical", "public_affairs"},
    "SITREP": {"casualty_medical", "public_affairs"},
    "CASREP": {"public_affairs"},
    "MEDIA": {"casualty_medical"},
}


@dataclass(slots=True)
class RetrievalResult:
    chunk_id: str
    text: str
    source_file: str
    source_sha256: str
    document_title: str
    doctrinal_ref: str
    doctrinal_page_ref: str | None
    section_id: str | None
    chapter: str | None
    publisher: str
    pdf_page_index: int
    printed_page_label: str | None
    doctrine_type: str
    section_title: str | None
    scores: dict[str, float | int | None]

    def to_dict(self) -> dict[str, Any]:
        return {
            "chunk_id": self.chunk_id,
            "text": self.text,
            "source_file": self.source_file,
            "source_sha256": self.source_sha256,
            "document_title": self.document_title,
            "doctrinal_ref": self.doctrinal_ref,
            "doctrinal_page_ref": self.doctrinal_page_ref,
            "section_id": self.section_id,
            "chapter": self.chapter,
            "publisher": self.publisher,
            "pdf_page_index": self.pdf_page_index,
            "printed_page_label": self.printed_page_label,
            "doctrine_type": self.doctrine_type,
            "section_title": self.section_title,
            "scores": self.scores,
        }


class HybridRetriever:
    def __init__(self, settings: Settings):
        self.settings = settings
        chunks_path = settings.index_dir / "chunks.jsonl"
        vectors_path = settings.index_dir / "vectors.npy"
        index_path = settings.index_dir / "doctrine.faiss"
        manifest_path = settings.index_dir / "manifest.json"
        required_artifacts = (chunks_path, vectors_path, index_path, manifest_path)
        if not all(path.is_file() for path in required_artifacts):
            raise FileNotFoundError(
                f"RAG index is incomplete. Run `python scripts/ingest.py` after placing PDFs in "
                f"{settings.data_dir / 'doctrine_pdfs'}"
            )

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.manifest = manifest
        if manifest.get("schema_version") != 1:
            raise ValueError("Unsupported index manifest schema; rebuild the index")
        if manifest.get("embedding_model") != settings.embedding_model:
            raise ValueError(
                "The configured embedding model does not match the indexed model. "
                "Restore the matching model setting or rebuild the index."
            )
        expected_hashes = manifest.get("artifact_sha256", {})
        for artifact_path in (chunks_path, vectors_path, index_path):
            expected_hash = expected_hashes.get(artifact_path.name)
            if not expected_hash:
                raise ValueError(f"Index manifest is missing the checksum for {artifact_path.name}")
            digest = hashlib.sha256()
            with artifact_path.open("rb") as artifact:
                for block in iter(lambda: artifact.read(1024 * 1024), b""):
                    digest.update(block)
            if digest.hexdigest() != expected_hash:
                raise ValueError(
                    f"Index artefact checksum mismatch: {artifact_path.name}. Rebuild the full index."
                )

        self.chunks = [json.loads(line) for line in chunks_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if not self.chunks:
            raise ValueError("The RAG index contains no chunks")
        self.vectors = np.load(vectors_path, mmap_mode=None).astype(np.float32)
        if self.vectors.ndim != 2:
            raise ValueError("Embedding vectors must be a 2D matrix; rebuild the index")
        if not np.isfinite(self.vectors).all():
            raise ValueError("Embedding matrix contains NaN or infinite values; rebuild the index")
        if manifest.get("normalized_embeddings") is not True:
            raise ValueError("Index manifest does not certify normalized embeddings; rebuild the index")
        vector_norms = np.linalg.norm(self.vectors, axis=1)
        if not np.allclose(vector_norms, 1.0, rtol=1e-3, atol=1e-3):
            raise ValueError("Embedding vectors are not unit-normalized; rebuild the index")
        if len(self.chunks) != self.vectors.shape[0]:
            raise ValueError("Index metadata and vector counts do not match; rebuild the index")
        if manifest.get("chunk_count") != len(self.chunks):
            raise ValueError("Index manifest chunk count does not match its artefacts; rebuild the index")
        chunk_ids = [chunk.get("chunk_id") for chunk in self.chunks]
        if any(not isinstance(chunk_id, str) or not chunk_id for chunk_id in chunk_ids):
            raise ValueError("Index has a missing or invalid chunk_id; rebuild the index")
        if len(set(chunk_ids)) != len(chunk_ids):
            raise ValueError("Index contains duplicate chunk IDs; rebuild the index")
        self.faiss_index = faiss.read_index(str(index_path))
        if self.faiss_index.d != self.vectors.shape[1]:
            raise ValueError("FAISS dimension and embedding matrix dimension do not match")
        if self.faiss_index.ntotal != len(self.chunks):
            raise ValueError("FAISS index and chunk manifest counts do not match")
        if self.faiss_index.metric_type != faiss.METRIC_INNER_PRODUCT:
            raise ValueError("FAISS index must use inner-product search over normalized vectors")
        if manifest.get("embedding_dimension") != int(self.vectors.shape[1]):
            raise ValueError("Index manifest embedding dimension does not match the vector matrix")
        if len(self.vectors) and not np.allclose(
            self.faiss_index.reconstruct(0), self.vectors[0], rtol=1e-4, atol=1e-5
        ):
            raise ValueError("FAISS index contents do not match vectors.npy; rebuild the full index")

        self.embedding_model = SentenceTransformer(settings.embedding_model, device=settings.device)
        corpus_tokens = [tokenize(chunk["text"]) for chunk in self.chunks]
        self.bm25 = BM25Okapi(corpus_tokens)
        self.reranker: CrossEncoder | None = None
        if settings.reranker_enabled:
            self.reranker = CrossEncoder(settings.reranker_model, max_length=512, device=settings.device)

    def _candidate_indices(self, query: str) -> tuple[list[int], np.ndarray, list[int], list[int]]:
        query_tokens = tokenize(query)
        sparse_scores = np.asarray(self.bm25.get_scores(query_tokens), dtype=np.float32)
        sparse_k = min(self.settings.sparse_top_k, len(self.chunks))
        positive_sparse = np.flatnonzero(sparse_scores > 0)
        sparse_order = positive_sparse[np.argsort(-sparse_scores[positive_sparse])] if positive_sparse.size else positive_sparse
        sparse_indices = sparse_order[:sparse_k].astype(int).tolist()

        query_vector = self.embedding_model.encode(
            [query], normalize_embeddings=True, convert_to_numpy=True
        ).astype(np.float32)
        dense_k = min(self.settings.dense_top_k, len(self.chunks))
        _, dense_ids = self.faiss_index.search(query_vector, dense_k)
        dense_indices = [int(idx) for idx in dense_ids[0] if int(idx) >= 0]
        fused = reciprocal_rank_fusion(
            {"sparse": sparse_indices, "dense": dense_indices}, self.settings.rrf_k
        )
        ordered = sorted(fused, key=fused.get, reverse=True)
        return ordered, sparse_scores, sparse_indices, dense_indices

    def _deduplicate_pages(self, indices: list[int]) -> list[int]:
        seen: set[tuple[str, int]] = set()
        output: list[int] = []
        for index in indices:
            metadata = self.chunks[index]
            key = (metadata["source_file"], int(metadata["pdf_page_index"]))
            if key not in seen:
                seen.add(key)
                output.append(index)
        return output

    def retrieve(self, query: str, inject_type: str, top_k: int | None = None) -> tuple[list[RetrievalResult], str, dict]:
        if inject_type not in TYPE_PRIMARY:
            raise ValueError(f"Unsupported inject type: {inject_type}")
        if not query.strip():
            raise ValueError("Retrieval query cannot be empty")

        # The same deterministic type expansion as the notebook, but threshold decisions
        # are deliberately omitted until relevance scores are calibrated on a gold set.
        expanded_query = query
        if inject_type == "INTREP":
            expanded_query = f"{query} intelligence preparation threat assessment information gaps"

        ordered, sparse_scores, sparse_indices, dense_indices = self._candidate_indices(expanded_query)
        primary = TYPE_PRIMARY[inject_type]
        allowed = TYPE_RELATED[inject_type]
        forbidden = TYPE_FORBIDDEN[inject_type]

        primary_pool = [i for i in ordered if self.chunks[i].get("doctrine_type") == primary]
        related_pool = [i for i in ordered if self.chunks[i].get("doctrine_type") in allowed]
        fallback_pool = [i for i in ordered if self.chunks[i].get("doctrine_type") not in forbidden]
        requested_k = top_k or self.settings.final_top_k

        # Do not stop at one or two primary-category chunks when the UI asks for more.
        # Fill from allowed related categories, then use a weak fallback only if necessary.
        if len(primary_pool) >= requested_k:
            chosen_pool, retrieval_stage = primary_pool, "primary"
        elif primary_pool:
            chosen_pool = list(primary_pool)
            chosen_set = set(chosen_pool)
            chosen_pool.extend(index for index in related_pool if index not in chosen_set)
            if len(chosen_pool) < requested_k:
                chosen_set = set(chosen_pool)
                chosen_pool.extend(index for index in fallback_pool if index not in chosen_set)
                retrieval_stage = "weak_primary"
            else:
                retrieval_stage = "primary+related"
        elif related_pool:
            chosen_pool, retrieval_stage = related_pool, "related"
        else:
            chosen_pool, retrieval_stage = fallback_pool, "weak_primary"

        pool_limit = min(max(self.settings.rerank_candidates, requested_k), len(chosen_pool))
        candidates = chosen_pool[:pool_limit]
        if not candidates:
            return [], retrieval_stage, {"candidate_count": 0, "sparse_count": len(sparse_indices), "dense_count": len(dense_indices)}

        rrf_scores = reciprocal_rank_fusion(
            {"sparse": sparse_indices, "dense": dense_indices}, self.settings.rrf_k
        )
        rerank_raw: dict[int, float] = {}
        if self.reranker is not None:
            pairs = [(expanded_query, self.chunks[index]["text"]) for index in candidates]
            logits = np.asarray(self.reranker.predict(pairs, batch_size=8, show_progress_bar=False), dtype=np.float32).reshape(-1)
            if logits.shape[0] != len(candidates) or not np.isfinite(logits).all():
                raise RuntimeError("Cross-encoder returned invalid reranker scores")
            normalized = minmax(logits)
            rerank_raw = {idx: float(score) for idx, score in zip(candidates, logits)}
            relevance = {idx: float(score) for idx, score in zip(candidates, normalized)}
        else:
            rrf_values = np.asarray([rrf_scores.get(i, 0.0) for i in candidates], dtype=np.float32)
            normalized = minmax(rrf_values)
            relevance = {idx: float(score) for idx, score in zip(candidates, normalized)}
            rerank_raw = {idx: float(rrf_scores.get(idx, 0.0)) for idx in candidates}

        ranked = sorted(candidates, key=lambda idx: relevance[idx], reverse=True)
        ranked = self._deduplicate_pages(ranked)
        final_k = min(top_k or self.settings.final_top_k, len(ranked))
        selected = mmr_select(ranked, relevance, self.vectors, final_k, self.settings.mmr_lambda)

        results: list[RetrievalResult] = []
        for index in selected:
            chunk = self.chunks[index]
            sparse_rank = sparse_indices.index(index) + 1 if index in sparse_indices else None
            dense_rank = dense_indices.index(index) + 1 if index in dense_indices else None
            results.append(
                RetrievalResult(
                    chunk_id=chunk["chunk_id"],
                    text=chunk["text"],
                    source_file=chunk["source_file"],
                    source_sha256=chunk.get("source_sha256", "unknown"),
                    document_title=chunk.get("document_title", chunk["source_file"]),
                    doctrinal_ref=chunk.get("doctrinal_ref", chunk["source_file"]),
                    doctrinal_page_ref=chunk.get("doctrinal_page_ref"),
                    section_id=chunk.get("section_id"),
                    chapter=chunk.get("chapter"),
                    publisher=chunk.get("publisher", "Unknown"),
                    pdf_page_index=int(chunk["pdf_page_index"]),
                    printed_page_label=chunk.get("printed_page_label"),
                    doctrine_type=chunk.get("doctrine_type", "unknown"),
                    section_title=chunk.get("section_title"),
                    scores={
                        "bm25_rank": sparse_rank,
                        "bm25_score": float(sparse_scores[index]),
                        "dense_rank": dense_rank,
                        "rrf_score": float(rrf_scores.get(index, 0.0)),
                        "reranker_raw": rerank_raw.get(index),
                        "relevance_normalized": relevance.get(index, 0.0),
                    },
                )
            )
        diagnostics = {
            "candidate_count": len(candidates),
            "sparse_count": len(sparse_indices),
            "dense_count": len(dense_indices),
            "reranker_enabled": self.reranker is not None,
        }
        return results, retrieval_stage, diagnostics
