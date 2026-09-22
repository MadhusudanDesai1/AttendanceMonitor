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

## Impact & Evaluation / Benchmarking

This project does not currently have a labeled object-detection dataset with bounding-box ground truth, so standard YOLO metrics such as precision, recall, mAP@50, mAP@50:95, and F1-score cannot be computed from the repository as it stands. Instead, the most meaningful benchmark for this attendance-monitoring system is a comparison between the traditional attendance method and the automated detector count.

### What is being compared?

- Traditional method: manual headcount or scheduled expected attendance for a class session.
- Automated method: the count produced by the YOLOv8-based detector in the app.
- Reference source: the project schedule (`data/schedule.xlsx`) and stored attendance logs in `attendance.db`.

### Current benchmarking approach

A practical evaluation is to compare each saved detector count to the expected class attendance for the corresponding class session and measure the difference using metrics such as:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Mean Signed Error (bias)
- MAPE (Mean Absolute Percentage Error)
- Percentage of readings within ±5 students
- Percentage of readings within ±10 students

This is a count-comparison benchmark, not a model-accuracy benchmark. It quantifies how close the computer-vision attendance tool is to the expected classroom count without requiring pixel-level labels.

### Current measured benchmark from this project

The project already contains attendance logs and expected attendance data, so the benchmark can be computed from real project records. The measured values from the current dataset are:

- Rows compared: 24
- Mean detected count: 21.62
- Mean reference count: 27.79
- MAE: 6.17 students
- RMSE: 8.09 students
- Mean signed error: -6.17 students
- MAPE: 22.49%
- Within ±5 students: 41.67%
- Within ±10 students: 95.83%
- Max absolute error: 28.00 students

These values show that the tool is reasonably close to the expected attendance count in most sessions, but it still undercounts in some cases. This is useful for practical attendance monitoring assessment and can guide tuning of confidence thresholds, camera placement, or detection intervals.

### How to reproduce this benchmark

Run the evaluation script included in the project:

```bash
python evaluate_model.py
```

This script compares the saved attendance counts to the expected attendance values and writes the result to `evaluation_results.txt`.

### Important note

This project is currently suitable for operational impact measurement and attendance-count benchmarking, but it is not yet suitable for full YOLO object-detection evaluation until a proper labeled validation dataset is added.

## Development & Testing

To run the application in debug mode for development purposes:

```bash
python app.py --debug
```

To generate simulated dummy data for testing analytics functionality:

```bash
python generate_dummy_data.py
```
