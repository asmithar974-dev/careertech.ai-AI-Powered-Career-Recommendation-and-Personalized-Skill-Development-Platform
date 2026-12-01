
from src.career_recommender import CareerRecommender

recommender = CareerRecommender()

student_skills = [
    "Python",
    "Machine Learning",
    "Pandas",
    "SQL",
    "Statistics",
    "Data Visualization"
]

results, valid, unknown = recommender.recommend(
    student_skills,
    top_n=5
)

print("Recognized skills:", valid)
print("Unknown skills:", unknown)

print("\nCareer Recommendations:")
print(results.to_string(index=False))
