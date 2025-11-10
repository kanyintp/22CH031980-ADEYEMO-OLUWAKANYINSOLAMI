import sqlite3
import os

DB_NAME = 'database.db'


if os.path.exists(DB_NAME):
    os.remove(DB_NAME)

try:

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()


    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analysis_log (
            id INTEGER PRIMARY KEY,
            dominant_emotion TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')


    conn.commit()
    conn.close()

    print(f"Successfully created {DB_NAME} and the analysis_log table.")

except sqlite3.Error as e:
    print(f"SQLite error: {e}")