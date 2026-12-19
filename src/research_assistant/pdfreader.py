
from pathlib import Path
import pymupdf


def extract_pdf_text(pdf_path: str) -> str:
    """Extract text from a PDF document."""

    if not pdf_path or not pdf_path.strip():
        raise ValueError("PDF path cannot be empty.")

    file_path = Path(pdf_path.strip())

    # Validate file extension first
    if file_path.suffix.lower() != ".pdf":
        raise ValueError("The provided file is not a PDF.")

    # Check whether file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if not file_path.is_file():
        raise ValueError("The provided path is not a file.")

    extracted_pages = []

    try:
        with pymupdf.open(file_path) as document:

            if document.is_encrypted:
                raise ValueError("Encrypted PDFs are not supported.")

            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text("text").strip()

                if page_text:
                    extracted_pages.append(
                        f"--- Page {page_number} ---\n{page_text}"
                    )

    except pymupdf.FileDataError as error:
        raise ValueError(
            f"Invalid or corrupted PDF: {error}"
        ) from error

    return "\n\n".join(extracted_pages)
