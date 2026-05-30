import sqlite3
import pandas as pd
import random
import os
from datetime import datetime, timedelta
import config

def generate_data():
    print("Generating 1-hour class schedule and 7-day rolling dummy data...")
    
    # 1. Generate Schedule (Excel)
    classes = [
        {"Course": "AI Fundamentals Lab", "Expected": 30, "Start": "09:00", "End": "10:00"},
        {"Course": "Quantum Computing Lab", "Expected": 20, "Start": "10:30", "End": "11:30"},
        {"Course": "Operating Systems Lab", "Expected": 35, "Start": "13:00", "End": "14:00"},
        {"Course": "Data Science Boot Camp", "Expected": 40, "Start": "14:30", "End": "15:30"}
    ]
    
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    schedule_data = []
    
    for day in days:
        for c in classes:
            schedule_data.append({
                "Day": day,
                "Start Time": c["Start"],
                "End Time": c["End"],
                "Course": c["Course"],
                "Expected Students": c["Expected"]
            })
            
    df = pd.DataFrame(schedule_data)
    df.to_excel(config.SCHEDULE_FILE, index=False)
    print(f"Created {len(schedule_data)} classes in {config.SCHEDULE_FILE}")

    # 2. Generate Database Logs
    conn = sqlite3.connect(config.DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM attendance_logs")
    
    today = datetime.now()
    start_date = today - timedelta(days=6) 
    
    logs_added = 0
    # Loop through the last 7 days
    for i in range(7):
        current_date = start_date + timedelta(days=i)
        day_name = current_date.strftime("%A")
        
        # Skip Sundays
        if day_name == "Sunday": continue 
        
        for c in classes:
            hour = int(c["Start"].split(":")[0])
            minute = random.randint(10, 50)
            log_time = current_date.replace(hour=hour, minute=minute, second=0)
            
            # Stop generating if the fake class time is in the future
            if log_time > today: continue
            
            # Simulate attendance
            attended = max(1, c["Expected"] - random.randint(2, 8))
            timestamp_str = log_time.strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute('''
                INSERT INTO attendance_logs (timestamp, detected_count, status)
                VALUES (?, ?, ?)
            ''', (timestamp_str, attended, c["Course"]))
            logs_added += 1

    conn.commit()
    conn.close()
    print(f"Injected {logs_added} fake attendance logs into the database.")
    print("Done! Dummy data generation complete.")

if __name__ == "__main__":
    generate_data()