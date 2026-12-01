
from utils.profile import save_profile, get_profile

# Use an existing registered user ID
user_id = 1

success, message = save_profile(
    user_id,
    "B.Tech",
    "Artificial Intelligence and Data Science",
    "KLN College of Engineering",
    3,
    "AI/ML Engineer"
)

print(message)

profile = get_profile(user_id)

print("\nStudent Profile:")
print(profile)
