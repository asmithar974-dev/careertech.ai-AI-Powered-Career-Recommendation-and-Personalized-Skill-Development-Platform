
from pypdf import PdfReader


def extract_pdf_text(pdf_source):
    """
    Extract text from a PDF resume.
    Accepts a PDF path or uploaded PDF file.
    """

    try:
        reader = PdfReader(pdf_source)

        extracted_text = []

        for page in reader.pages:
            page_text = page.extract_text() or ""

            if page_text.strip():
                extracted_text.append(page_text)

        return "\n".join(extracted_text).strip()

    except Exception as error:
        raise ValueError(
            f"Unable to extract PDF text: {error}"
        ) from error
