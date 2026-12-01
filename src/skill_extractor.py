
import re


# Technical skills vocabulary
SKILL_DICTIONARY = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "MySQL",
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Analytics",
    "Data Science",
    "Power BI",
    "Excel",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "OpenCV",
    "NLP",
    "Computer Vision",
    "Streamlit",
    "Git",
    "GitHub"
]


def extract_skills(resume_text):

    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    found_skills = []

    for skill in SKILL_DICTIONARY:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill)
            + r"(?!\w)"
        )

        if re.search(pattern, resume_text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
