
from pathlib import Path

from src.resume_parser import extract_pdf_text
from src.skill_extractor import extract_skills


BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "sample_resume.pdf"


if not PDF_PATH.exists():

    print("Resume PDF not found!")

else:

    # Step 1: Extract resume text
    resume_text = extract_pdf_text(PDF_PATH)

    # Step 2: Extract technical skills
    skills = extract_skills(resume_text)

    # Step 3: Display results
    print("\n===== RESUME SKILL EXTRACTION =====")

    print("\nSkills identified:")

    for skill in skills:
        print("✔", skill)

    print("\nTotal skills identified:", len(skills))
