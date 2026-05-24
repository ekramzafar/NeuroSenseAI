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

response TEXT

)

""")

conn.commit()

def save_history(message,response):

    cursor.execute(

    """

    INSERT INTO history
    (message,response)

    VALUES (?,?)

    """,

    (message,response)

    )

    conn.commit()

def get_history():

    cursor.execute(

    "SELECT * FROM history"

    )

    return cursor.fetchall()