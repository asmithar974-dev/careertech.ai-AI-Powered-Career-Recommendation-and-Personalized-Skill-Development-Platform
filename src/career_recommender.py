
import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.neighbors import NearestNeighbors


CAREER_DATA = {
    "career": [
        "AI Engineer",
        "Machine Learning Engineer",
        "Data Scientist",
        "Data Analyst",
        "Data Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Full Stack Developer",
        "Python Developer",
        "Java Developer",
        "Cybersecurity Analyst",
        "Cloud Engineer",
        "DevOps Engineer",
        "Database Administrator",
        "Mobile App Developer",
        "Software Tester"
    ],
    "skills": [
        ["python", "machine learning", "deep learning", "tensorflow", "pytorch"],
        ["python", "machine learning", "scikit-learn", "tensorflow", "model deployment"],
        ["python", "statistics", "pandas", "numpy", "machine learning"],
        ["python", "sql", "excel", "power bi", "statistics"],
        ["python", "sql", "mysql", "etl", "data engineering"],
        ["html", "css", "javascript", "react"],
        ["python", "java", "sql", "fastapi", "node.js"],
        ["html", "css", "javascript", "react", "node.js", "sql"],
        ["python", "sql", "fastapi", "django", "git"],
        ["java", "spring boot", "sql", "oops", "git"],
        ["networking", "linux", "cybersecurity", "python", "security tools"],
        ["aws", "azure", "linux", "cloud computing", "networking"],
        ["linux", "docker", "kubernetes", "aws", "ci/cd"],
        ["sql", "mysql", "oracle", "database", "database design"],
        ["java", "kotlin", "android", "mobile development"],
        ["python", "selenium", "testing", "automation", "javascript"]
    ]
}


class CareerRecommender:

    def __init__(self):
        self.data = pd.DataFrame(CAREER_DATA)

        self.encoder = MultiLabelBinarizer()
        self.X = self.encoder.fit_transform(self.data["skills"])

        self.model = NearestNeighbors(
            n_neighbors=5,
            metric="cosine"
        )

        self.model.fit(self.X)

    def recommend(self, student_skills, top_n=5):

        student_skills = [
            skill.strip().lower()
            for skill in student_skills
        ]

        input_vector = self.encoder.transform([student_skills])

        distances, indices = self.model.kneighbors(
            input_vector,
            n_neighbors=min(top_n, len(self.data))
        )

        results = []

        for distance, index in zip(distances[0], indices[0]):

            career = self.data.iloc[index]["career"]
            required_skills = self.data.iloc[index]["skills"]

            matched = [
                skill for skill in required_skills
                if skill in student_skills
            ]

            missing = [
                skill for skill in required_skills
                if skill not in student_skills
            ]

            coverage = (
                len(matched) / len(required_skills) * 100
            )

            results.append({
                "career": career,
                "matched_skills": matched,
                "missing_skills": missing,
                "skill_coverage": round(coverage, 2),
                "similarity": round((1 - distance) * 100, 2)
            })

        return results
