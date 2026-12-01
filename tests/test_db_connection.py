from database.db import get_connection


# Test database connection
def test_database_connection():

    connection = get_connection()

    if connection.is_connected():

        print("Database connection successful!")

        print(
            "Connected to:",
            connection.database
        )

    connection.close()


# Run the function
test_database_connection()