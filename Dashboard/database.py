import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "nids_db")

if not DB_PASSWORD:
    raise ValueError(
        "DB_PASSWORD is not set. Add it to Dashboard/.env "
        "or set it as an environment variable."
    )

password = quote_plus(DB_PASSWORD)

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{password}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)


def initialize_database():
    """Create the tables required by the dashboard if they do not exist."""
    with engine.begin() as connection:
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS traffic_logs (
                id BIGINT AUTO_INCREMENT PRIMARY KEY,
                timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                source_ip VARCHAR(45) NULL,
                destination_ip VARCHAR(45) NULL,
                source_port INT NULL,
                destination_port INT NULL,
                protocol VARCHAR(20) NULL,
                flow_duration DOUBLE NULL,
                prediction VARCHAR(100) NOT NULL,
                confidence DOUBLE NULL
            )
        """))

        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS security_alerts (
                id BIGINT AUTO_INCREMENT PRIMARY KEY,
                timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                source_ip VARCHAR(45) NULL,
                destination_ip VARCHAR(45) NULL,
                attack_type VARCHAR(100) NOT NULL,
                severity VARCHAR(30) NOT NULL,
                description TEXT NULL
            )
        """))


def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT DATABASE()"))
            print("MySQL connection successful!")
            print("Connected database:", result.scalar())
    except Exception as error:
        print("Connection failed:", error)


if __name__ == "__main__":
    initialize_database()
    test_connection()
