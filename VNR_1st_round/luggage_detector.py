from PIL import Image, ImageDraw, ImageFont
import numpy as np
from ultralytics import YOLO
import pyttsx3
import time

class LuggageDetector:
    def __init__(self, use_webcam=True, video_path=None):
        # Initialize YOLO model
        self.model = YOLO('yolov8n.pt')
        
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        
        # Set up video source
        if use_webcam:
            import cv2
            self.cap = cv2.VideoCapture(0)
        else:
            import cv2
            self.cap = cv2.VideoCapture(video_path)
            
        # Check if video source is opened successfully
        if not self.cap.isOpened():
            raise ValueError("Error: Could not open video source")
            
        # Initialize variables for tracking
        self.last_detection_time = 0
        self.announcement_cooldown = 3  # seconds between announcements
        
    def process_frame(self, frame):
        # Convert frame to PIL Image
        frame_pil = Image.fromarray(frame)
        draw = ImageDraw.Draw(frame_pil)
        
        # Run YOLO detection
        results = self.model(frame)
        
        # Process results
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Get box coordinates
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                
                # Get class and confidence
                cls = int(box.cls[0])
                conf = float(box.conf[0])
                
                # Check if the detected object is luggage-related (suitcase, backpack, etc.)
                class_name = result.names[cls]
                if class_name in ['suitcase', 'backpack', 'handbag'] and conf > 0.5:
                    # Draw bounding box
                    draw.rectangle([(x1, y1), (x2, y2)], outline='green', width=2)
                    
                    # Add label
                    label = f"{class_name}: {conf:.2f}"
                    draw.text((x1, y1 - 10), label, fill='green')
                    
                    # Provide audio feedback
                    current_time = time.time()
                    if current_time - self.last_detection_time > self.announcement_cooldown:
                        self.engine.say(f"Detected {class_name}")
                        self.engine.runAndWait()
                        self.last_detection_time = current_time
        
        # Convert back to numpy array
        return np.array(frame_pil)
    
    def run(self):
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    break
                
                # Process frame
                processed_frame = self.process_frame(frame)
                
                # Display result
                import cv2
                cv2.imshow('Luggage Detection', processed_frame)
                
                # Break loop on 'q' press
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
        finally:
            self.cap.release()
            cv2.destroyAllWindows()
            self.engine.stop()

if __name__ == "__main__":
    # Create detector instance (use webcam by default)
    detector = LuggageDetector(use_webcam=True)
    
    # Run detection
    detector.run() 