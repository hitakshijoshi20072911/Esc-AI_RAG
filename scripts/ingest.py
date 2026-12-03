from __future__ import annotations

import json
import sys
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from escai.ingestion import extract_pdf_chunks, sha256_file, write_jsonl  # noqa: E402
from escai.settings import get_settings  # noqa: E402


def main() -> None:
    settings = get_settings()
    pdf_dir = settings.data_dir / "doctrine_pdfs"
    output_dir = settings.index_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    pdf_paths = sorted(pdf_dir.glob("*.pdf"))
    if not pdf_paths:
        raise SystemExit(
            f"No PDF files found in {pdf_dir}. Add approved, unclassified/releasable documents and rerun."
        )

    all_chunks = []
    source_stats = []
    seen_source_hashes: dict[str, str] = {}
    for pdf_path in pdf_paths:
        source_hash = sha256_file(pdf_path)
        if source_hash in seen_source_hashes:
            source_stats.append({
                "source_file": pdf_path.name,
                "source_sha256": source_hash,
                "chunks": 0,
                "duplicate_of": seen_source_hashes[source_hash],
            })
            print(f"  Skipping byte-identical duplicate of {seen_source_hashes[source_hash]}")
            continue
        seen_source_hashes[source_hash] = pdf_path.name
        print(f"Extracting {pdf_path.name} ...")
        try:
            chunks, stats = extract_pdf_chunks(pdf_path)
        except Exception as exc:
            raise SystemExit(f"Failed to process {pdf_path.name}: {type(exc).__name__}: {exc}") from exc
        all_chunks.extend(chunks)
        source_stats.append(stats)
        print(f"  pages={stats['pages']} chunks={stats['chunks']} skipped_pages={len(stats['skipped_low_text_pages'])}")

    if not all_chunks:
        raise SystemExit("PDF files were found, but no extractable text chunks were produced")

    chunks_path = output_dir / "chunks.jsonl"
    vectors_path = output_dir / "vectors.npy"
    faiss_path = output_dir / "doctrine.faiss"
    manifest_path = output_dir / "manifest.json"

    # The manifest is written last and fingerprints the three aligned artefacts.
    # A partial/interrupted rebuild is detected at API startup instead of silently loaded.
    write_jsonl(all_chunks, chunks_path)
    texts = [chunk.text for chunk in all_chunks]
    print(f"Embedding {len(texts)} chunks with {settings.embedding_model} on {settings.device} ...")
    model = SentenceTransformer(settings.embedding_model, device=settings.device)
    vectors = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        normalize_embeddings=True,
        convert_to_numpy=True,
    ).astype(np.float32)
    vector_index = faiss.IndexFlatIP(vectors.shape[1])
    vector_index.add(vectors)
    np.save(vectors_path, vectors)
    faiss.write_index(vector_index, str(faiss_path))

    manifest = {
        "schema_version": 1,
        "chunker_version": "page-aware-paragraph-v1",
        "chunk_parameters": {"target_words": 420, "max_words": 600, "overlap_words": 50},
        "chunk_count": len(all_chunks),
        "embedding_model": settings.embedding_model,
        "embedding_dimension": int(vectors.shape[1]),
        "normalized_embeddings": True,
        "artifact_sha256": {
            path.name: sha256_file(path) for path in (chunks_path, vectors_path, faiss_path)
        },
        "sources": source_stats,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nIndex ready: {len(all_chunks)} chunks from {len(pdf_paths)} PDFs")
    print(f"Index directory: {output_dir.resolve()}")


if __name__ == "__main__":
    main()
