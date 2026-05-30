import pandas as pd
import sqlite3
import config

def get_analytics_data():
    """Pulls all raw data and expected counts for the frontend to process."""
    conn = sqlite3.connect(config.DB_PATH)
    logs_df = pd.read_sql_query("SELECT * FROM attendance_logs", conn)
    conn.close()

    if logs_df.empty:
        return {"records": []}

    # Load expected counts
    try:
        schedule_df = pd.read_excel(config.SCHEDULE_FILE)
        expected_mapping = schedule_df.groupby('Course')['Expected Students'].max().to_dict()
    except Exception:
        expected_mapping = {}

    logs_df['timestamp'] = pd.to_datetime(logs_df['timestamp'])
    
    data = []
    for _, row in logs_df.iterrows():
        course = row['status']
        data.append({
            "datetime": row['timestamp'].strftime("%Y-%m-%d %H:%M:%S"),
            "date": row['timestamp'].strftime("%Y-%m-%d"),
            "course": course,
            "attended": int(row['detected_count']),
            "expected": int(expected_mapping.get(course, 0))
        })

    return {"records": data}