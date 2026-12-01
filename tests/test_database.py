
from database.db import get_connection

try:
    connection = get_connection()

    if connection.is_connected():
        print("MySQL connection successful!")

        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")

        print("\nAvailable tables:")

        for table in cursor.fetchall():
            print(table[0])

        cursor.close()
        connection.close()

except Exception as e:
    print("Database connection failed:", e)
