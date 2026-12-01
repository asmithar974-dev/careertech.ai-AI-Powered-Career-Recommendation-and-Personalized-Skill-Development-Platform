
from pathlib import Path

from src.resume_parser import extract_pdf_text
from src.job_matcher import match_resume_with_job


BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "sample_resume.pdf"


if not PDF_PATH.exists():

    print("Resume PDF not found!")

else:

    # Extract resume text
    resume_text = extract_pdf_text(PDF_PATH)

    # Sample job description
    job_description = """
    We are looking for an AI and Machine Learning Intern.

    Required technical skills:
    Python, SQL, Machine Learning, Deep Learning,
    TensorFlow, NumPy, Pandas.

    Knowledge of model development and data analytics
    is preferred.
    """

    # Perform job matching
    result = match_resume_with_job(
        resume_text,
        job_description
    )

    print("\n===== JOB DESCRIPTION MATCHING =====")

    print("\nResume Skills:")
    print(result["resume_skills"])

    print("\nRequired Skills:")
    print(result["required_skills"])

    print("\nMatched Skills:")
    print(result["matched_skills"])

    print("\nMissing Skills:")
    print(result["missing_skills"])

    print("\nSkill Coverage:")
    print(str(result["skill_coverage"]) + "%")

    print("\nResume-Job Similarity:")
    print(str(result["similarity_percent"]) + "%")
