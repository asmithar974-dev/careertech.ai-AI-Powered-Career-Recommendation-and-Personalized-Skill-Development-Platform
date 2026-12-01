
from database.db import get_connection


def _to_db_text(value):
    """Convert lists or other values into database-friendly text."""
    if value is None:
        return ""

    if isinstance(value, (list, tuple, set)):
        return ", ".join(str(item).strip() for item in value if str(item).strip())

    return str(value).strip()


def get_profile(user_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT *
            FROM student_profiles
            WHERE user_id = %s
            """,
            (user_id,)
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


def save_profile(user_id, profile_data):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO student_profiles (
                user_id,
                college_name,
                degree,
                department,
                study_year,
                target_career,
                graduation_year,
                technical_skills,
                programming_languages,
                career_interests,
                education_details
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)

            ON DUPLICATE KEY UPDATE
                college_name = VALUES(college_name),
                degree = VALUES(degree),
                department = VALUES(department),
                study_year = VALUES(study_year),
                target_career = VALUES(target_career),
                graduation_year = VALUES(graduation_year),
                technical_skills = VALUES(technical_skills),
                programming_languages = VALUES(programming_languages),
                career_interests = VALUES(career_interests),
                education_details = VALUES(education_details),
                updated_at = CURRENT_TIMESTAMP
            """,
            (
                user_id,
                profile_data.get("college_name"),
                profile_data.get("degree"),
                profile_data.get("department"),
                profile_data.get("study_year"),
                profile_data.get("target_career"),
                profile_data.get("graduation_year"),
                _to_db_text(profile_data.get("technical_skills")),
                _to_db_text(profile_data.get("programming_languages")),
                _to_db_text(profile_data.get("career_interests")),
                _to_db_text(profile_data.get("education_details"))
            )
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
