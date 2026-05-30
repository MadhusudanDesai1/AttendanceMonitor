import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# File paths
SCHEDULE_FILE = os.path.join(BASE_DIR, "data", "schedule.xlsx")
DB_PATH = os.path.join(BASE_DIR, "attendance.db")
MODEL_PATH = os.path.join(BASE_DIR, "yolov8n.pt")

# Camera & Detection Settings
# Use 0 for your laptop's webcam, or put an "rtsp://..." string here later
CAMERA_SOURCE = 0 

# Performance Tuning (Run YOLO every X seconds instead of every single frame)
PROCESS_INTERVAL_SECONDS = 1.0  

# YOLO class ID for "person" is 0
TARGET_CLASS_ID = 0