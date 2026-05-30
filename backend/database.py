import sqlite3
import os

DB_PATH = os.getenv("DB_PATH", "health_app.db")


def get_db_connection():
    """Open and return a SQLite connection with row_factory for dict-like rows."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the patients table if it doesn't already exist."""
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS patients (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name     TEXT    NOT NULL,
            date_of_birth TEXT    NOT NULL,
            email         TEXT    NOT NULL,
            glucose       REAL    NOT NULL,
            haemoglobin   REAL    NOT NULL,
            cholesterol   REAL    NOT NULL,
            remarks       TEXT,
            created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # Trigger to auto-update updated_at on row update
    conn.execute(
        """
        CREATE TRIGGER IF NOT EXISTS update_timestamp
        AFTER UPDATE ON patients
        FOR EACH ROW
        BEGIN
            UPDATE patients SET updated_at = CURRENT_TIMESTAMP WHERE id = OLD.id;
        END
        """
    )

    conn.commit()
    conn.close()
    print("✅ Database initialized successfully.")


if __name__ == "__main__":
    init_db()