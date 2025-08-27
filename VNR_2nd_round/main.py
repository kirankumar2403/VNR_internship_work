import cv2
import numpy as np
from ultralytics import YOLO
from scipy.spatial.distance import euclidean
import pyttsx3
import pytesseract
import argparse
import time

# Import improved OCR module
try:
    from improved_ocr import ocr_from_roi_enhanced
    IMPROVED_OCR_AVAILABLE = True
except ImportError:
    IMPROVED_OCR_AVAILABLE = False

# Try to import barcode libraries, but treat them as optional.
# This prevents the program from crashing if the underlying DLLs cannot be loaded.
try:
    from pyzbar import pyzbar
    PYZBAR_AVAILABLE = True
except (ImportError, FileNotFoundError):
    PYZBAR_AVAILABLE = False

try:
    from pylibdmtx import pylibdmtx
    PYLIBDMTX_AVAILABLE = True
except (ImportError, FileNotFoundError):
    PYLIBDMTX_AVAILABLE = False

# --- Tesseract OCR Configuration ---
# If tesseract is not in your PATH, you must point to it here
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


# --- Constants ---
FOCAL_LENGTH = 800
KNOWN_BAG_WIDTH = 0.5  # meters

# --- Initialize Text-to-Speech Engine ---
engine = pyttsx3.init()

# --- Helper Functions ---
def speak(text):
    """Uses text-to-speech to announce the given text."""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f" [ERROR] Text-to-speech failed: {e}")

def decode_markers(frame, roi):
    """Decodes QR codes and Data Matrix codes in a given ROI."""
    found_markers = []
    
    # Use pylibdmtx if available
    if PYLIBDMTX_AVAILABLE:
        decoded_objects = pylibdmtx.decode(roi)
        for obj in decoded_objects:
            found_markers.append(obj.data.decode("utf-8"))

    # Use pyzbar as a fallback if available
    if not found_markers and PYZBAR_AVAILABLE:
        decoded_objects = pyzbar.decode(roi)
        for obj in decoded_objects:
            found_markers.append(obj.data.decode("utf-8"))

    return found_markers

def ocr_from_roi(roi):
    """Performs OCR on a given ROI to extract text."""
    if not roi.size > 0: return ""
    _, thresh = cv2.threshold(roi, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return pytesseract.image_to_string(thresh, config='--psm 6').strip()

def estimate_distance(pixel_width, known_width, focal_length):
    """Estimates the distance to an object."""
    if pixel_width == 0: return -1
    return (known_width * focal_length) / pixel_width

def main(args):
    """Main function to run the bag detection and identification system."""
    
    print("\n" + "="*50)
    print("  Real-Time Luggage Detection for the Visually Impaired")
    print("="*50)

    # --- Print Settings ---
    print("\n[SETTINGS]")
    print(f"  - Video Source: {'Webcam' if not args.video else args.video}")
    print(f"  - Target Bag ID: '{args.bag_id}'")
    print(f"  - OCR Enabled by Default: {'Yes' if args.enable_ocr else 'No (Press o to toggle)'}")
    print(f"  - Improved OCR: {'Available' if IMPROVED_OCR_AVAILABLE else 'Not Available'}")
    if not PYZBAR_AVAILABLE: print("  - pyzbar: [Not Loaded]")
    if not PYLIBDMTX_AVAILABLE: print("  - pylibdmtx: [Not Loaded]")
    print("-"*50)

    # --- Initialization ---
    model = YOLO('yolov8n.pt')
    cap = cv2.VideoCapture(args.video if args.video else 0)

    if not cap.isOpened():
        print("[FATAL ERROR] Could not open video source. Exiting.")
        return

    # --- Runtime variables ---
    ocr_enabled = args.enable_ocr
    frame_count = 0
    user_bag_alerts = 0
    start_time = time.time()

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        print(f"\n--- [ FRAME {frame_count} ] ---")

        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        results = model(frame, verbose=False)
        detections_in_frame = 0

        for r in results:
            for box in r.boxes:
                class_id = int(box.cls[0])
                if class_id in [24, 26, 28]: # backpack, handbag, suitcase
                    detections_in_frame += 1
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    class_name = model.names[class_id]

                    print(f"  [+] Detected '{class_name.capitalize()}'")
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 255), 2)
                    
                    # --- Distance ---
                    distance = estimate_distance(x2 - x1, KNOWN_BAG_WIDTH, FOCAL_LENGTH)
                    if distance > 0:
                        dist_text = f"Dist: {distance:.2f} m"
                        cv2.putText(frame, dist_text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                        print(f"      - Distance: {distance:.2f} meters")

                    # --- Identification ---
                    bag_roi = gray_frame[y1:y2, x1:x2]
                    found_user_bag = False
                    ocr_text = None
                    # Markers (QR/DataMatrix)
                    markers = decode_markers(frame, bag_roi)
                    if markers:
                        print(f"      - ID Marker Found: '{', '.join(markers)}'")
                        if any(args.bag_id in m for m in markers):
                            found_user_bag = True

                    # OCR (always print label if enabled)
                    if ocr_enabled:
                        ocr_text = ocr_from_roi_enhanced(bag_roi)
                        print(f"      - Text Found (OCR): '{ocr_text}'")
                        if not found_user_bag and ocr_text and args.bag_id in ocr_text:
                            found_user_bag = True
                    
                    # Alert
                    if found_user_bag:
                        user_bag_alerts += 1
                        speak(f"Your bag has been detected at {distance:.2f} meters")
                        print("      >>> !!! YOUR BAG IDENTIFIED !!! <<<")
                        cv2.putText(frame, "!!! YOUR BAG !!!", (x1, y1 - 30), cv2.FONT_HERSHEY_DUPLEX, 0.8, (0, 255, 0), 2)
                    
                    # Slow down terminal output for readability
                    time.sleep(2)

        if detections_in_frame == 0:
            print("  [-] No relevant objects detected.")

        cv2.putText(frame, "Press 'q' to quit | 'o' to toggle OCR", (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
        cv2.imshow('Luggage Detection System', frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            print("\n'q' pressed. Exiting...")
            break
        elif key == ord('o'):
            ocr_enabled = not ocr_enabled
            print(f"\n--- OCR has been {'ENABLED' if ocr_enabled else 'DISABLED'} ---")

    # --- Final Summary ---
    end_time = time.time()
    total_time = end_time - start_time
    fps = frame_count / total_time if total_time > 0 else 0

    print("\n" + "="*50)
    print("  SESSION SUMMARY")
    print("="*50)
    print(f"  - Total frames processed: {frame_count}")
    print(f"  - Total run time: {total_time:.2f} seconds")
    print(f"  - Average FPS: {fps:.2f}")
    print(f"  - Your bag was identified {user_bag_alerts} time(s).")
    print("\nSystem shutting down. Goodbye!\n")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Real-Time Bag Detection for the Visually Impaired.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument('--video', type=str, help="Path to a video file. If not provided, uses the webcam.")
    parser.add_argument('--bag_id', type=str, default="MyBag", help="Identifier for your bag (text in QR code or on label).")
    parser.add_argument('--enable_ocr', action='store_true', help="Enable slow OCR processing by default.")
    
    args = parser.parse_args()
    main(args)