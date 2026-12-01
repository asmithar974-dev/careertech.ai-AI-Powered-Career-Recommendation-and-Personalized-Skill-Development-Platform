
# ==========================================
# SKILL GAP ANALYSIS
# ==========================================

# Required skills for different careers

CAREER_SKILLS = {

    "AI Engineer": [
        "Python",
        "NumPy",
        "Pandas",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "SQL",
        "Scikit-learn",
        "Model Deployment"
    ],

    "Machine Learning Engineer": [
        "Python",
        "NumPy",
        "Pandas",
        "Machine Learning",
        "Deep Learning",
        "Scikit-learn",
        "TensorFlow",
        "PyTorch",
        "SQL",
        "Model Deployment"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Statistics",
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Data Visualization"
    ],

    "Data Scientist": [
        "Python",
        "SQL",
        "Statistics",
        "Pandas",
        "NumPy",
        "Machine Learning",
        "Deep Learning",
        "Scikit-learn",
        "Matplotlib"
    ],

    "Data Engineer": [
        "Python",
        "SQL",
        "MySQL",
        "ETL",
        "Data Warehousing",
        "Apache Spark",
        "Cloud Computing",
        "Data Pipelines"
    ],

    "Software Developer": [
        "Python",
        "Java",
        "Data Structures",
        "Algorithms",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "Git"
    ]
}


# Normalize skill names for comparison

def normalize_skill(skill):

    return skill.strip().lower()


# Perform skill gap analysis

def analyze_skill_gap(student_skills, selected_career):

    if selected_career not in CAREER_SKILLS:
        raise ValueError("Invalid career selected")

    required_skills = CAREER_SKILLS[selected_career]

    student_skill_map = {
        normalize_skill(skill): skill.strip()
        for skill in student_skills
        if skill.strip()
    }

    required_skill_map = {
        normalize_skill(skill): skill
        for skill in required_skills
    }

    available_skills = []
    missing_skills = []

    for normalized, original in required_skill_map.items():

        if normalized in student_skill_map:
            available_skills.append(original)

        else:
            missing_skills.append(original)

    total_skills = len(required_skills)

    if total_skills == 0:
        coverage = 0

    else:
        coverage = round(
            len(available_skills) / total_skills * 100,
            2
        )

    result = {
        "career": selected_career,
        "required_skills": required_skills,
        "available_skills": available_skills,
        "missing_skills": missing_skills,
        "total_skills": total_skills,
        "matched_count": len(available_skills),
        "missing_count": len(missing_skills),
        "skill_coverage": coverage
    }

    return result
