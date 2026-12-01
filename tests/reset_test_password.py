
import bcrypt
from database.db import get_connection

email = "teststudent@example.com"
new_password = "Test@12345"

connection = get_connection()
cursor = connection.cursor()

# Generate a secure password hash
password_hash = bcrypt.hashpw(
    new_password.encode("utf-8"),
    bcrypt.gensalt()
).decode("utf-8")

query = """
    UPDATE users
    SET password_hash = %s
    WHERE email = %s
"""

cursor.execute(query, (password_hash, email))
connection.commit()

if cursor.rowcount > 0:
    print("Test account password reset successfully!")
else:
    print("No account found with this email.")

cursor.close()
connection.close()
