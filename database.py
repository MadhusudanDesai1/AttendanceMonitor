import sqlite3
from datetime import datetime
import config

def init_db():
    """Creates the attendance table if it doesn't exist yet."""
    conn = sqlite3.connect(config.DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            detected_count INTEGER NOT NULL,
            status TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

def log_attendance(count, status="Active"):
    """Saves a single detection snapshot to the database."""
    conn = sqlite3.connect(config.DB_PATH)
    cursor = conn.cursor()
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute('''
        INSERT INTO attendance_logs (timestamp, detected_count, status)
        VALUES (?, ?, ?)
    ''', (timestamp, count, status))
    
    conn.commit()
    conn.close()

def get_all_logs():
    """Fetches all saved attendance records from newest to oldest."""
    conn = sqlite3.connect(config.DB_PATH)
    conn.row_factory = sqlite3.Row  # This lets us access columns by name
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM attendance_logs ORDER BY timestamp DESC')
    rows = cursor.fetchall()
    conn.close()
    
    # Convert SQLite rows into standard Python dictionaries
    return [dict(row) for row in rows]

if __name__ == "__main__":
    init_db()



    