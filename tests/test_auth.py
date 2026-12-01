
from utils.auth import login_user

success, user = login_user(
    "teststudent@example.com",
    "Test@12345"
)

if success:
    print("Login successful!")
    print("User ID:", user["user_id"])
    print("Welcome:", user["full_name"])
else:
    print("Login failed. Check the email and password.")
