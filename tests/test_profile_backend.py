from utils.profile import save_profile, get_profile

# Replace 1 with your actual user_id
user_id = 1

# Student information
profile_data = {
    "full_name": "Test Student",
    "college_name": "KLN College of Engineering",
    "degree": "B.Tech",
    "department": "Artificial Intelligence and Data Science",
    "graduation_year": 2027,
    "technical_skills": "Python, Pandas, NumPy",
    "programming_languages": "Python, Java",
    "career_interests": "AI Engineer, Data Analyst",
    "education_details": "B.Tech AI and Data Science"
}

# Save profile
result = save_profile(user_id, profile_data)

print("Save result:", result)

# Retrieve profile
saved_profile = get_profile(user_id)

print("\nRetrieved Profile:")
print(saved_profile)