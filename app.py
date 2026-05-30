from flask import Flask, render_template, Response, jsonify, request, send_file
from detection import YoloDetector
import excel_handler
import database
import analytics_helper
import generate_dummy_data
import atexit
import time
import pandas as pd
import sqlite3
import config
import io

app = Flask(__name__)

detector = YoloDetector()
detector.start()
atexit.register(lambda: detector.stop())

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/reports')
def reports_page():
    return render_template('reports.html')

@app.route('/analytics')
def analytics_page():
    return render_template('analytics.html')

@app.route('/api/analytics_data')
def api_analytics_data():
    return jsonify(analytics_helper.get_analytics_data())

def gen_frames():
    while True:
        frame = detector.get_frame()
        if frame is not None:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        else:
            time.sleep(0.1)

@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/api/status')
def api_status():
    count = detector.get_count()
    session_data = excel_handler.get_current_session()
    return jsonify({
        'student_count': count,
        'status': 'active',
        'course': session_data['course'],
        'expected_count': session_data['expected']
    })

@app.route('/api/save')
def save_record():
    count = detector.get_count()
    session_data = excel_handler.get_current_session()
    course_name = session_data['course']
    database.log_attendance(count, status=course_name)
    return jsonify({"status": "success", "message": f"Saved: {count} students recorded for {course_name}!"})

@app.route('/api/add_class', methods=['POST'])
def add_class():
    data = request.json
    success = excel_handler.add_new_class(
        day=data['day'], start_time=data['start_time'], end_time=data['end_time'],
        course=data['course'], expected=data['expected']
    )
    if success:
        return jsonify({"status": "success", "message": f"{data['course']} added to schedule!"})
    else:
        return jsonify({"status": "error", "message": "Failed to update Excel."}), 500

@app.route('/api/reports')
def get_reports_data():
    return jsonify(database.get_all_logs())

@app.route('/api/reset_data', methods=['POST'])
def reset_data():
    conn = sqlite3.connect(config.DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM attendance_logs")
    conn.commit()
    conn.close()
    return jsonify({"status": "success", "message": "All database logs wiped clean."})

@app.route('/api/generate_dummy', methods=['POST'])
def generate_dummy():
    generate_dummy_data.generate_data()
    return jsonify({"status": "success", "message": "7-day rolling dummy data injected!"})

@app.route('/api/export_excel')
def export_excel():
    """Generates a polished Excel file merging DB logs with Expected Counts."""
    # 1. Fetch the raw logs
    conn = sqlite3.connect(config.DB_PATH)
    df = pd.read_sql_query("SELECT id as ID, timestamp as 'Date & Time', status as 'Class Session', detected_count as 'Students Present' FROM attendance_logs", conn)
    conn.close()
    
    # 2. Fetch the expected counts from the schedule
    try:
        schedule_df = pd.read_excel(config.SCHEDULE_FILE)
        expected_mapping = schedule_df.groupby('Course')['Expected Students'].max().to_dict()
    except Exception:
        expected_mapping = {}

    # 3. Add the 'Expected Students' column matching the Class Session
    df['Expected Students'] = df['Class Session'].map(expected_mapping).fillna(0).astype(int)
    
    # 4. Force Date to be a pure string so Excel doesn't turn it into #### hashes
    df['Date & Time'] = df['Date & Time'].astype(str)

    # 5. Write directly to an in-memory Excel file
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Final Attendance Report')
    output.seek(0)
    
    return send_file(output, download_name='Final_Attendance_Report.xlsx', as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)