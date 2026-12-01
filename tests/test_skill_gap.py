
from src.skill_gap import analyze_skill_gap


student_skills = [
    "Python",
    "NumPy",
    "Pandas",
    "SQL"
]

career = "AI Engineer"

result = analyze_skill_gap(
    student_skills,
    career
)

print("Career:", result["career"])

print("Available skills:")
print(result["available_skills"])

print("Missing skills:")
print(result["missing_skills"])

print("Skill coverage:")
print(result["skill_coverage"], "%")
