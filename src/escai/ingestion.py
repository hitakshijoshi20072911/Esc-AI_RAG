from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

import fitz

LIST_ITEM_RE = re.compile(r"^\s*(?:[-–—•▪◦*]\s+|\(\w+\)\s+|\d{1,3}[.)]\s+|[A-Z][.)]\s+)")
HEADING_RE = re.compile(
    r"^(?:CHAPTER\s+[\wIVX-]+(?:\s+[-–—:.]?\s*[A-Z][A-Z0-9 /,&()'’-]{2,})?|"
    r"SECTION\s+[\wIVX-]+(?:\s+[-–—:.]?\s*[A-Z][A-Z0-9 /,&()'’-]{2,})?|"
    r"\d+(?:[.-]\d+){0,3}\.?\s+[A-Z][A-Z0-9 /,&()'’-]{3,}|"
    r"APPENDIX\s+[A-Z0-9]+(?:\s+[-–—:.]?\s*[A-Z][A-Z0-9 /,&()'’-]{2,})?)\s*$",
    re.IGNORECASE,
)


@dataclass(slots=True)
class DoctrineChunk:
    chunk_id: str
    text: str
    source_file: str
    document_title: str
    doctrinal_ref: str
    doctrinal_page_ref: str | None
    section_id: str | None
    chapter: str | None
    publisher: str
    source_sha256: str
    pdf_page_index: int
    printed_page_label: str | None
    doctrine_type: str
    section_title: str | None
    word_count: int

    def to_dict(self) -> dict:
        return asdict(self)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def classify_source(filename: str) -> tuple[str, str]:
    """Infer a broad source category from a filename; publisher labels remain provisional."""
    name = re.sub(r"[^a-z0-9]+", "_", filename.casefold()).strip("_")

    # Specific document families must be checked before broad words such as "operations".
    if "joint_doctrine" in name and "indian" in name:
        return "joint_operations", "Indian Armed Forces (filename-derived; verify)"
    if any(token in name for token in ("fm_3_61", "jp_3_61", "public_affairs", "media_operations")):
        return "public_affairs", "US Joint / Army (filename-derived; verify)"
    if any(token in name for token in ("wargam", "war_gam", "uk_handbook", "british")):
        return "wargaming", "UK (filename-derived; verify)"
    if any(token in name for token in ("atp_4_02", "fm_4_02", "casualty", "medevac", "medical", "health_system")):
        return "casualty_medical", "US Army (filename-derived; verify)"
    if any(token in name for token in ("fm_2", "fm2", "jp_2", "jp2", "intelligence", "ajp_2")):
        return "intelligence", "US / Joint / NATO (filename-derived; verify)"
    if any(token in name for token in ("fm_3_0", "fm3_0", "ajp_3", "operations")):
        return "operations", "US / NATO (filename-derived; verify)"
    if "indian" in name or "joint_doctrine" in name:
        return "joint_operations", "Indian Armed Forces (filename-derived; verify)"
    return "general_doctrine", "Unknown"


def normalize_page_text(raw_text: str) -> str:
    """Normalize layout noise while retaining paragraph, heading and list boundaries."""
    text = raw_text.replace("\r\n", "\n").replace("\r", "\n")
    paragraphs: list[str] = []
    current: list[str] = []

    def flush() -> None:
        if current:
            paragraphs.append(" ".join(current).strip())
            current.clear()

    for raw_line in text.split("\n"):
        line = re.sub(r"[\t\u00a0 ]+", " ", raw_line).strip()
        if not line:
            flush()
            continue
        if HEADING_RE.match(line):
            flush()
            paragraphs.append(line)
            continue
        if LIST_ITEM_RE.match(line):
            flush()
            current.append(line)
            continue
        current.append(line)

    flush()
    return "\n\n".join(paragraph for paragraph in paragraphs if paragraph).strip()


def split_long_paragraph(paragraph: str, max_words: int) -> list[str]:
    words = paragraph.split()
    if len(words) <= max_words:
        return [paragraph]

    sentences = re.split(r"(?<=[.!?])\s+", paragraph)
    output: list[str] = []
    current: list[str] = []
    count = 0
    for sentence in sentences:
        sentence_words = sentence.split()
        if len(sentence_words) > max_words:
            if current:
                output.append(" ".join(current))
                current, count = [], 0
            for offset in range(0, len(sentence_words), max_words):
                output.append(" ".join(sentence_words[offset : offset + max_words]))
            continue
        if current and count + len(sentence_words) > max_words:
            output.append(" ".join(current))
            current, count = [], 0
        current.append(sentence)
        count += len(sentence_words)
    if current:
        output.append(" ".join(current))
    return output


def chunk_page(text: str, target_words: int = 420, max_words: int = 600, overlap_words: int = 50) -> list[tuple[str, str | None]]:
    """Create paragraph-aware chunks while preserving section labels and page scope."""
    if target_words < 50 or max_words < target_words or overlap_words < 0:
        raise ValueError("Require 50 <= target_words <= max_words and overlap_words >= 0")

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    expanded: list[str] = []
    for paragraph in paragraphs:
        expanded.extend(split_long_paragraph(paragraph, max_words))

    chunks: list[tuple[str, str | None]] = []
    current: list[str] = []
    current_words = 0
    active_section: str | None = None
    chunk_section: str | None = None

    def flush() -> None:
        nonlocal current, current_words, chunk_section
        if current:
            content = "\n\n".join(part for part in current if part).strip()
            if content:
                chunks.append((content, chunk_section))
        current = []
        current_words = 0
        chunk_section = active_section

    def carry_from_current(next_word_count: int) -> str:
        allowed = min(overlap_words, max(0, max_words - next_word_count))
        if allowed == 0 or not current:
            return ""
        return " ".join("\n\n".join(current).split()[-allowed:])

    for paragraph in expanded:
        word_count = len(paragraph.split())
        is_heading = bool(HEADING_RE.match(paragraph))

        if is_heading:
            if current and current_words >= 50:
                flush()
            active_section = paragraph[:140]
            if not current:
                chunk_section = active_section

        if current and current_words + word_count > target_words:
            carry = carry_from_current(word_count)
            flush()
            current = [carry, paragraph] if carry else [paragraph]
            current_words = len(carry.split()) + word_count
            if chunk_section is None:
                chunk_section = active_section
        else:
            if not current and chunk_section is None:
                chunk_section = active_section
            current.append(paragraph)
            current_words += word_count

    if current:
        flush()
    return [(content, section) for content, section in chunks if len(content.split()) >= 30]



def extract_doctrinal_page_ref(text: str) -> str | None:
    """Extract explicit printed doctrinal references; never substitute a PDF page number."""
    search_zones = [text[:500], text[-500:] if len(text) > 500 else ""]
    patterns = (
        (r"\bATP\s+(\d+-\d+(?:\.\d+)?)\s+\(INCL\s+C\d+\)\s+(\d+-\d+)\b", lambda m: f"ATP {m.group(1)} {m.group(2)}"),
        (r"\bFM\s+(\d+-\d+)\s+\(INCL\s+C\d+\)\s+(\d+-\d+)\b", lambda m: f"FM {m.group(1)} {m.group(2)}"),
        (r"\bJP\s+(\d+-\d+)\s+([IVX]+-\d+)\b", lambda m: f"JP {m.group(1)} {m.group(2)}"),
        (r"\bFM\s+(\d+-\d+)\s+(\d+-\d+)\b", lambda m: f"FM {m.group(1)} {m.group(2)}"),
        (r"\bATP\s+(\d+-\d+(?:\.\d+)?)\s+(\d+-\d+)\b", lambda m: f"ATP {m.group(1)} {m.group(2)}"),
        (r"\bAJP-(\d+(?:\.\d+)?)\s+([\d.]+)\b", lambda m: f"AJP-{m.group(1)} {m.group(2)}"),
        (r"\bChapter\s+(\d+)\s+(\d+-\d+)\b", lambda m: f"Chapter {m.group(1)} {m.group(2)}"),
        (r"\bWargaming\s+Handbook\s+(\d+)\b", lambda m: f"UK Wargaming Handbook p.{m.group(1)}"),
    )
    for zone in search_zones:
        for pattern, formatter in patterns:
            match = re.search(pattern, zone, re.IGNORECASE)
            if match:
                return formatter(match)
    return None


def extract_section_metadata(text: str, fallback_title: str | None) -> tuple[str | None, str | None, str | None]:
    """Recover common chapter/section identifiers from the chunk's leading text."""
    head = text[:900]
    patterns = (
        (r"^\s*CHAPTER\s*[-–]?\s*(\d+)\s+([^\n]{5,120})", "chapter"),
        (r"^\s*Chapter\s+(\d+)\s*[—–\-:.]+\s*([^\n]{5,120})", "chapter"),
        (r"^\s*SECTION\s+([IVX]+|\d+)\s*[-–:.]+\s*([^\n]{5,120})", "section"),
        (r"^\s*Section\s+([IVX]+|\d+)\s*[—–\-:.]+\s*([^\n]{5,120})", "section"),
        (r"^\s*(\d+[-.]\d+(?:[-.]\d+)?)\.?\s+([A-Z][^\n]{5,120})", "numbered"),
        (r"^\s*(\d+\.\d+(?:\.\d+)?)\s+([A-Z][^\n]{5,120})", "numbered"),
        (r"^\s*(\d+)\.\s+([A-Z][^\n]{5,120})", "numbered"),
        (r"^\s*Appendix\s+([A-Z])\s+([^\n]{5,120})", "appendix"),
    )
    for pattern, kind in patterns:
        match = re.search(pattern, head, re.IGNORECASE | re.MULTILINE)
        if match:
            identifier = match.group(1).strip()
            title = match.group(2).strip(" .:-")
            chapter = identifier if kind == "chapter" else (identifier.split("-")[0].split(".")[0] if kind == "numbered" else None)
            if kind == "chapter":
                identifier = f"Chapter {identifier}"
            elif kind == "section":
                identifier = f"Section {identifier}"
            elif kind == "appendix":
                identifier = f"Appendix {identifier}"
            return identifier, title[:140], chapter
    return None, fallback_title, None


def front_matter_skip_reason(text: str) -> str | None:
    """Skip clear TOC/front-matter pages without heuristic jumps into the document."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    first_lines = "\n".join(lines[:6]).casefold()
    explicit_front_matter = re.search(
        r"^\s*(?:foreword|preface|acknowledg(?:e)?ments?|table of contents|"
        r"list of figures|list of tables|conditions of release)\s*$",
        first_lines,
        re.IGNORECASE | re.MULTILINE,
    )
    if explicit_front_matter:
        return "front_matter_heading"
    dotted_leaders = len(re.findall(r"\.{3,}", text))
    if dotted_leaders >= 3:
        return "table_of_contents_leaders"
    return None

def extract_pdf_chunks(pdf_path: Path, target_words: int = 420, max_words: int = 600) -> tuple[list[DoctrineChunk], dict]:
    source_hash = sha256_file(pdf_path)
    doctrine_type, publisher = classify_source(pdf_path.name)
    chunks: list[DoctrineChunk] = []
    skipped_pages: list[int] = []
    skipped_front_matter_pages: list[dict[str, int | str]] = []

    with fitz.open(pdf_path) as document:
        page_count = len(document)
        metadata = document.metadata or {}
        metadata_title = (metadata.get("title") or "").strip()
        sample_text = " ".join(document[index].get_text("text", sort=True) for index in range(min(3, page_count)))
        publication_match = re.search(
            r"\b(?:FM|ATP|JP|ADP|AJP|JDP|CJCSI)\s*\d+(?:[-./]\d+)*\b",
            f"{pdf_path.stem} {metadata_title} {sample_text}",
            re.IGNORECASE,
        )
        doctrinal_ref = re.sub(r"\s+", " ", publication_match.group(0)).upper() if publication_match else pdf_path.stem
        document_title = metadata_title or pdf_path.stem.replace("_", " ").replace("-", " ")
        for page_index, page in enumerate(document, start=1):
            raw = page.get_text("text", sort=True)
            cleaned = normalize_page_text(raw)
            if len(cleaned) < 50:
                skipped_pages.append(page_index)
                continue
            skip_reason = front_matter_skip_reason(cleaned)
            if skip_reason:
                skipped_front_matter_pages.append({"page": page_index, "reason": skip_reason})
                continue
            page_label: str | None = None
            try:
                candidate_label = page.get_label()
                page_label = candidate_label.strip() if candidate_label else None
            except (AttributeError, RuntimeError):
                page_label = None

            for local_index, (chunk_text, section) in enumerate(
                chunk_page(cleaned, target_words=target_words, max_words=max_words), start=1
            ):
                text_hash = hashlib.sha256(chunk_text.encode("utf-8")).hexdigest()[:12]
                stable_id = f"{source_hash[:12]}-p{page_index:04d}-c{local_index:03d}-{text_hash}"
                section_id, parsed_section_title, chapter = extract_section_metadata(chunk_text, section)
                chunks.append(
                    DoctrineChunk(
                        chunk_id=stable_id,
                        text=chunk_text,
                        source_file=pdf_path.name,
                        document_title=document_title,
                        doctrinal_ref=doctrinal_ref,
                        doctrinal_page_ref=extract_doctrinal_page_ref(chunk_text),
                        section_id=section_id,
                        chapter=chapter,
                        publisher=publisher,
                        source_sha256=source_hash,
                        pdf_page_index=page_index,
                        printed_page_label=page_label,
                        doctrine_type=doctrine_type,
                        section_title=parsed_section_title,
                        word_count=len(chunk_text.split()),
                    )
                )

    stats = {
        "source_file": pdf_path.name,
        "source_sha256": source_hash,
        "pages": page_count,
        "chunks": len(chunks),
        "skipped_low_text_pages": skipped_pages,
        "skipped_front_matter_pages": skipped_front_matter_pages,
        "doctrine_type": doctrine_type,
    }
    return chunks, stats


def write_jsonl(records: Iterable[DoctrineChunk], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record.to_dict(), ensure_ascii=False) + "\n")
