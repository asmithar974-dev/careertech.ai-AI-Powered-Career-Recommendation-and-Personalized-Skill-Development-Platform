
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.skill_extractor import extract_skills


def match_resume_with_job(resume_text, job_description):

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    # Extract skills
    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    # Normalize skills for comparison
    resume_skill_map = {
        skill.strip().lower(): skill
        for skill in resume_skills
        if isinstance(skill, str) and skill.strip()
    }

    required_skill_map = {
        skill.strip().lower(): skill
        for skill in required_skills
        if isinstance(skill, str) and skill.strip()
    }

    # Find matched and missing skills
    matched_keys = set(resume_skill_map) & set(required_skill_map)
    missing_keys = set(required_skill_map) - set(resume_skill_map)

    matched_skills = [
        required_skill_map[key] for key in sorted(matched_keys)
    ]

    missing_skills = [
        required_skill_map[key] for key in sorted(missing_keys)
    ]

    # Calculate skill coverage
    total_required = len(required_skill_map)

    skill_coverage = (
        round(len(matched_skills) / total_required * 100, 2)
        if total_required else 0.0
    )

    # Calculate TF-IDF similarity
    try:
        vectorizer = TfidfVectorizer(stop_words="english")

        tfidf_matrix = vectorizer.fit_transform([
            resume_text,
            job_description
        ])

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        similarity_percent = round(similarity * 100, 2)

    except ValueError:
        similarity_percent = 0.0

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_coverage": skill_coverage,
        "similarity_percent": similarity_percent
    }
