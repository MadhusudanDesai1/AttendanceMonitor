import cv2
import threading
from ultralytics import YOLO

class YoloDetector:
    def __init__(self):
        # Initialize YOLO model
        self.model = YOLO('yolov8n.pt') 
        self.cap = cv2.VideoCapture(0)
        self.count = 0
        self.frame_bytes = None
        self.running = False
        self.lock = threading.Lock()

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._update, daemon=True)
        self.thread.start()

    def _update(self):
        while self.running:
            success, frame = self.cap.read()
            if not success:
                continue

            # Run YOLO detection for persons (class 0)
            results = self.model.predict(frame, classes=[0], conf=0.5, verbose=False)
            
            with self.lock:
                self.count = len(results[0].boxes)
                
                annotated_frame = results[0].plot() 
                
                # Encode the annotated frame instead of the raw frame
                ret, buffer = cv2.imencode('.jpg', annotated_frame)
                if ret:
                    self.frame_bytes = buffer.tobytes()

    def get_frame(self):
        with self.lock:
            return self.frame_bytes

    def get_count(self):
        with self.lock:
            return self.count

    def stop(self):
        self.running = False
        if self.cap.isOpened():
            self.cap.release()