
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "linklens.db"


def create_database():

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            url_status TEXT,
            risk_score INTEGER,
            risk_level TEXT,
            warnings TEXT,
            scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_scan(result):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scan_history
        (url, url_status, risk_score, risk_level, warnings)
        VALUES (?, ?, ?, ?, ?)
    """, (
        result["url"],
        result["url_status"],
        result["risk_score"],
        result["risk_level"],
        ", ".join(result["warnings"])
    ))

    connection.commit()
    connection.close()


def get_scan_history():

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, url, url_status, risk_score, risk_level, warnings, scanned_at
        FROM scan_history
        ORDER BY id DESC
    """)

    scans = [dict(row) for row in cursor.fetchall()]
    connection.close()

    return scans


def clear_scan_history():

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM scan_history")

    connection.commit()
    connection.close()


def delete_scan(scan_id):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM scan_history WHERE id = ?",
        (scan_id,)
    )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
    print("LinkLens database created successfully!")
