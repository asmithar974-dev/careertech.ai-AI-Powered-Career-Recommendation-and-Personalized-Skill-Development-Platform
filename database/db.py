
import os
import mysql.connector

from dotenv import load_dotenv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from the project root
load_dotenv(BASE_DIR / ".env")


def get_connection():

    required_settings = [
        "DB_HOST",
        "DB_USER",
        "DB_PASSWORD",
        "DB_NAME"
    ]

    missing_settings = [
        key for key in required_settings
        if os.getenv(key) is None
    ]

    if missing_settings:
        raise ValueError(
            "Missing database settings in .env: "
            + ", ".join(missing_settings)
        )

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT", "3306")),
        connection_timeout=10
    )

    return connection
