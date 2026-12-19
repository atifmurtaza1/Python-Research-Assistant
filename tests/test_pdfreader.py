
import pytest

from research_assistant.pdfreader import extract_pdf_text


def test_pdf_file_not_found():
    with pytest.raises(FileNotFoundError):
        extract_pdf_text("nonexistent_file.pdf")


def test_invalid_file_extension():
    with pytest.raises(ValueError, match="not a PDF"):
        extract_pdf_text("document.txt")


def test_empty_pdf_path():
    with pytest.raises(ValueError, match="cannot be empty"):
        extract_pdf_text("")


def test_pdf_text_extraction():
    pdf_path = (
        "/home/muntu/Downloads/"
        "Atif Murtaza resume (python dev).pdf"
    )

    text = extract_pdf_text(pdf_path)

    assert isinstance(text, str)
    assert len(text.strip()) > 0
