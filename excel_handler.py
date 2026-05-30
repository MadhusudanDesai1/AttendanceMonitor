import pandas as pd
import config
import os
from datetime import datetime

def get_current_session():
    """
    Reads the Excel schedule and returns the active session based on the current time.
    Returns None if no class is currently scheduled.
    """
    if not os.path.exists(config.SCHEDULE_FILE):
        return {"course": "No Schedule File", "expected": 0}

    try:
        # Read the Excel file
        df = pd.read_excel(config.SCHEDULE_FILE)
        
        # Get current day and time
        now = datetime.now()
        current_day = now.strftime("%A") # e.g., 'Monday', 'Saturday'
        current_time_str = now.strftime("%H:%M") # e.g., '14:30'

        # Filter for today's classes
        if 'Day' not in df.columns:
            return {"course": "Invalid Format", "expected": 0}
            
        today_classes = df[df['Day'] == current_day]

        # Check which class is active right now
        for _, row in today_classes.iterrows():
            # Format times to HH:MM strings for easy comparison
            start_time = str(row['Start Time'])[:5] 
            end_time = str(row['End Time'])[:5]     

            if start_time <= current_time_str <= end_time:
                return {
                    "course": row['Course'],
                    "expected": int(row['Expected Students'])
                }
                
        return {"course": "No Active Class", "expected": 0}
        
    except Exception as e:
        print(f"Excel Read Error: {e}")
        return {"course": "Error Reading Schedule", "expected": 0}

def add_new_class(day, start_time, end_time, course, expected):
    """Appends a new class row to the existing Excel schedule."""
    try:
        # Load the current schedule
        df = pd.read_excel(config.SCHEDULE_FILE)
        
        # Create a new row
        new_class = pd.DataFrame({
            'Day': [day],
            'Start Time': [start_time],
            'End Time': [end_time],
            'Course': [course],
            'Expected Students': [int(expected)]
        })
        
        # Combine them and save back to Excel
        updated_df = pd.concat([df, new_class], ignore_index=True)
        updated_df.to_excel(config.SCHEDULE_FILE, index=False)
        return True
    except Exception as e:
        print(f"Error saving to Excel: {e}")
        return False

if __name__ == "__main__":
    # Quick test when running this file directly
    print("Current Session:", get_current_session())