# Student Lab Detector

A Flask-based web application that uses YOLOv8 for real-time student detection and monitoring in laboratory environments. This application provides live video streaming, detection analytics, reporting, and data export capabilities.

## Table of Contents
- [Project Overview](#project-overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [API Endpoints](#api-endpoints)
- [Development & Testing](#development--testing)

## Project Overview
The Student Lab Detector is an automated attendance and monitoring system designed for university laboratory environments. By leveraging computer vision and the YOLOv8 object detection model, it can actively count the number of students present in a lab session in real-time. This eliminates the need for manual attendance tracking and provides instructors and administrators with valuable analytics on lab utilization.

## Features
- **Real-time Detection**: Live video stream processing using the YOLOv8 object detection model.
- **Video Feed**: Stream detection results directly to a clean, responsive web interface.
- **Analytics Dashboard**: View detection analytics, statistics, and historical data.
- **Reports Generation**: Generate detailed attendance reports comparing expected vs. actual student counts.
- **Data Export**: Export detection logs and comprehensive reports to Excel formats.
- **Database Management**: Robust SQLite database for storing detection records and timestamps.
- **Dynamic Scheduling**: Supports adding new classes and updating expected student counts.

## Requirements
- Python 3.8 or higher
- Flask 3.0.2
- Ultralytics (YOLOv8) 8.1.0
- OpenCV (opencv-python) 4.9.0.80
- Pandas 2.2.0
- openpyxl 3.1.2

## Installation

1. **Clone or download the repository:**
   ```bash
   git clone <repository_url>
   cd StudentLabDetector
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Ensure the YOLOv8 model file is present:**
   - Place the YOLOv8 model file (`yolov8n.pt`) in the project root directory.
   - Note: The model will automatically be downloaded on the first run if it is not present.

## Usage

1. **Start the application:**
   ```bash
   python app.py
   ```

2. **Access the web interface:**
   - Open your web browser and navigate to `http://localhost:5000`

3. **Main Features:**
   - **Dashboard**: View live video feed with real-time bounding boxes and detections.
   - **Reports**: View and manage attendance detection logs.
   - **Analytics**: Access the analytics dashboard with detection statistics and graphs.

## Project Structure
```
StudentLabDetector/
├── app.py                  # Main Flask application and API routing
├── detection.py            # YOLOv8 detector implementation and camera handling
├── database.py             # SQLite database operations and management
├── excel_handler.py        # Excel scheduling and export functionality
├── analytics_helper.py     # Analytics calculation and data processing
├── config.py               # Centralized configuration settings
├── generate_dummy_data.py  # Utility to generate test/dummy attendance data
├── requirements.txt        # Python dependencies
├── yolov8n.pt              # YOLOv8 model file (nano version)
├── data/                   # Data storage directory (e.g., schedule.xlsx)
├── templates/              # HTML templates (Flask views)
│   ├── index.html          # Main dashboard
│   ├── reports.html        # Reports page
│   └── analytics.html      # Analytics dashboard
└── static/                 # Static assets
    ├── css/
    │   └── style.css       # Application styling
    └── js/
        ├── script.js       # Main JavaScript logic
        └── chart.js        # Chart visualizations (if applicable)
```

## Configuration
Edit `config.py` to customize system behavior:
- Database settings and file paths
- Camera source configuration (`CAMERA_SOURCE` can be set to `0` for local webcam or an RTSP stream URL)
- Performance tuning (e.g., detection interval)

## API Endpoints
- `GET /` - Main dashboard UI
- `GET /reports` - Reports page UI
- `GET /analytics` - Analytics dashboard UI
- `GET /video_feed` - Stream MJPEG video feed
- `GET /api/analytics_data` - Fetch JSON analytics data
- `GET /api/status` - Check current application status and active session
- `POST /api/add_class` - Add a new class session to the schedule
- `GET /api/export_excel` - Export an attendance report as an Excel file

## Development & Testing
To run the application in debug mode for development purposes:
```bash
python app.py --debug
```

To generate simulated dummy data for testing analytics functionality:
```bash
python generate_dummy_data.py
```
