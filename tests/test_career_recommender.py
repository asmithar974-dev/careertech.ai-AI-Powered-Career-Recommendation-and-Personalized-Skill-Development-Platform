from src.career_recommender import recommend_careers

student_skills = [
    "Business intelligence and data analysis software",
    "Data mining software",
    "Data base reporting software"
]

results, valid_skills, invalid_skills = recommend_careers(
    student_skills,
    top_n=5
)

print("Valid skills:", valid_skills)
print("Invalid skills:", invalid_skills)

print("\nCareer Recommendations:")
print(results)