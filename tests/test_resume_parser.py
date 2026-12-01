
from pathlib import Path

from src.resume_parser import extract_pdf_text


BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "sample_resume.pdf"


if not PDF_PATH.exists():

    print("PDF file not found!")
    print("Expected location:", PDF_PATH)

else:

    resume_text = extract_pdf_text(PDF_PATH)

    print("\n===== EXTRACTED RESUME TEXT =====\n")

    print(resume_text)

    print("\n===== EXTRACTION SUMMARY =====")

    print("Characters extracted:", len(resume_text))

    if resume_text:
        print("Resume extraction successful!")
    else:
        print("No selectable text found in this PDF.")
