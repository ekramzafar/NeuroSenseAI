import sqlite3

conn = sqlite3.connect(
    "neurosense.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    message TEXT,
    response TEXT,
    stress_level TEXT,
    emotion TEXT
)
""")

# Migrate an existing database safely
cursor.execute("PRAGMA table_info(history)")
columns = [column[1] for column in cursor.fetchall()]

if "stress_level" not in columns:
    cursor.execute(
        "ALTER TABLE history ADD COLUMN stress_level TEXT"
    )

if "emotion" not in columns:
    cursor.execute(
        "ALTER TABLE history ADD COLUMN emotion TEXT"
    )

conn.commit()


def save_history(
    message,
    response,
    stress_level=None,
    emotion=None
):

    cursor.execute(
        """
        INSERT INTO history
        (message, response, stress_level, emotion)
        VALUES (?, ?, ?, ?)
        """,
        (
            message,
            response,
            stress_level,
            emotion
        )
    )

    conn.commit()


def get_history():

    cursor.execute(
        """
        SELECT
            id,
            message,
            response,
            stress_level,
            emotion
        FROM history
        ORDER BY id ASC
        """
    )

    return cursor.fetchall()