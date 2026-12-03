from escai.ingestion import chunk_page, normalize_page_text


def test_normalize_preserves_heading_and_paragraph_boundaries():
    raw = "CHAPTER 1 INTRODUCTION\nThis is a line\ncontinued here.\n\n1.1 GENERAL\nDetails here."
    normalized = normalize_page_text(raw)
    assert "CHAPTER 1 INTRODUCTION" in normalized
    assert "This is a line continued here." in normalized
    assert "\n\n" in normalized


def test_chunk_page_respects_maximum_words():
    text = "\n\n".join([f"Paragraph {i}. " + "doctrine content " * 80 for i in range(12)])
    chunks = chunk_page(text, target_words=150, max_words=180, overlap_words=20)
    assert chunks
    assert all(len(chunk.split()) <= 220 for chunk, _ in chunks)


def test_extract_pdf_chunks_tracks_physical_page_and_stable_source(tmp_path):
    import fitz

    from escai.ingestion import extract_pdf_chunks

    pdf_path = tmp_path / "FM_2-0_Intelligence.pdf"
    document = fitz.open()
    page = document.new_page()
    page.insert_textbox(fitz.Rect(60, 60, 520, 720), "FM 2-0 INTELLIGENCE\n\n" + ("This doctrine paragraph describes source reliability and reporting procedures. " * 20), fontsize=10)
    document.save(pdf_path)
    document.close()

    chunks, stats = extract_pdf_chunks(pdf_path)
    assert stats["pages"] == 1
    assert chunks
    assert all(chunk.pdf_page_index == 1 for chunk in chunks)
    assert all(chunk.source_sha256 == chunks[0].source_sha256 for chunk in chunks)
    assert chunks[0].doctrinal_ref == "FM 2-0"
    first_ids = [chunk.chunk_id for chunk in chunks]
    repeated_chunks, _ = extract_pdf_chunks(pdf_path)
    assert [chunk.chunk_id for chunk in repeated_chunks] == first_ids


def test_specific_report_families_are_not_misclassified_as_general_operations():
    from escai.ingestion import classify_source

    assert classify_source("FM_3-61_Public_Affairs_Operations.pdf")[0] == "public_affairs"
    assert classify_source("UK_War_Gaming_Handbook.pdf")[0] == "wargaming"
    assert classify_source("Joint_Doctrine_Indian_Armed_Forces.pdf")[0] == "joint_operations"


def test_long_chunking_preserves_section_metadata():
    text = "CHAPTER 1 INTRODUCTION\n\n" + ("This is a sentence with several words. " * 120)
    chunks = chunk_page(text, target_words=100, max_words=140, overlap_words=15)
    assert chunks
    assert chunks[0][1] == "CHAPTER 1 INTRODUCTION"


def test_normalizer_preserves_list_item_boundaries():
    raw = "Section overview\n- First requirement\ncontinued first requirement\n- Second requirement"
    normalized = normalize_page_text(raw)
    assert "First requirement continued first requirement" in normalized
    assert "\n\n- Second requirement" in normalized
