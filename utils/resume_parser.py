"""Utility for extracting plain text from an uploaded resume PDF."""

from pypdf import PdfReader


def extract_text_from_pdf(uploaded_file) -> str:
    """
    Extract text content from an uploaded PDF file (e.g. from Streamlit's
    file_uploader).

    Args:
        uploaded_file: A file-like object containing PDF bytes.

    Returns:
        The concatenated text of every page in the PDF.
    """
    reader = PdfReader(uploaded_file)
    text_parts = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text_parts.append(page_text)
    return "\n".join(text_parts).strip()
