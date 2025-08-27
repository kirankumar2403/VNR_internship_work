#!/usr/bin/env python3
"""
Test Script for Luggage Identification Feature
This script demonstrates how the identification system works with sample data.
"""

import cv2
import numpy as np
from pyzbar import pyzbar
import pytesseract

# Configure Tesseract path (adjust for your system)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def decode_markers(frame, roi):
    """Decodes QR codes and Data Matrix codes in a given ROI."""
    found_markers = []
    
    try:
        decoded_objects = pyzbar.decode(roi)
        for obj in decoded_objects:
            found_markers.append(obj.data.decode("utf-8"))
    except Exception as e:
        print(f"Error decoding markers: {e}")
    
    return found_markers

def ocr_from_roi(roi):
    """Performs OCR on a given ROI to extract text."""
    if not roi.size > 0: 
        return ""
    
    try:
        _, thresh = cv2.threshold(roi, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        return pytesseract.image_to_string(thresh, config='--psm 6').strip()
    except Exception as e:
        print(f"Error in OCR: {e}")
        return ""

def test_identification_methods():
    """Test the identification methods with sample data."""
    
    print("=" * 60)
    print("LUGGAGE IDENTIFICATION SYSTEM - TEST MODE")
    print("=" * 60)
    
    # Sample bag IDs to test
    test_bag_ids = [
        "MyLuggage123",
        "CollegeBag2024",
        "HomeLuggage",
        "TravelBag"
    ]
    
    print("\nTesting with the following bag IDs:")
    for i, bag_id in enumerate(test_bag_ids, 1):
        print(f"  {i}. {bag_id}")
    
    print("\n" + "=" * 60)
    print("IDENTIFICATION METHODS AVAILABLE:")
    print("=" * 60)
    
    print("\n1. QR CODE IDENTIFICATION:")
    print("   - Most reliable and fast")
    print("   - Works well in various lighting conditions")
    print("   - Can store longer identifiers")
    print("   - Example: Generate QR code with 'MyLuggage123'")
    
    print("\n2. DATA MATRIX CODE IDENTIFICATION:")
    print("   - Alternative to QR codes")
    print("   - Good for smaller spaces")
    print("   - High error correction")
    print("   - Example: Generate Data Matrix with 'CollegeBag2024'")
    
    print("\n3. OCR TEXT RECOGNITION:")
    print("   - Reads printed text on bags")
    print("   - No special codes needed")
    print("   - Requires good lighting and clear text")
    print("   - Example: Print 'HomeLuggage' on a label")
    
    print("\n" + "=" * 60)
    print("HOW TO TEST:")
    print("=" * 60)
    
    print("\nStep 1: Generate QR Codes")
    print("   python generate_qr_codes.py")
    
    print("\nStep 2: Test with Video File")
    print("   python main.py --video videos/IMG_3252.MOV --bag_id 'MyLuggage123'")
    
    print("\nStep 3: Test with Webcam")
    print("   python main.py --bag_id 'CollegeBag2024'")
    
    print("\nStep 4: Test with OCR Enabled")
    print("   python main.py --video videos/IMG_3252.MOV --bag_id 'HomeLuggage' --enable_ocr")
    
    print("\n" + "=" * 60)
    print("EXPECTED BEHAVIOR:")
    print("=" * 60)
    
    print("\nWhen your bag is identified, you will see:")
    print("  ✓ Green '!!! YOUR BAG !!!' text on video")
    print("  ✓ Distance measurement displayed")
    print("  ✓ Text-to-speech announcement")
    print("  ✓ Detection count in final summary")
    
    print("\n" + "=" * 60)
    print("TROUBLESHOOTING:")
    print("=" * 60)
    
    print("\nIf identification is not working:")
    print("  • Check lighting conditions")
    print("  • Ensure QR code/text is clearly visible")
    print("  • Try different camera angles")
    print("  • Verify bag_id matches exactly")
    print("  • Press 'o' to toggle OCR on/off")
    
    print("\n" + "=" * 60)
    print("READY TO TEST!")
    print("=" * 60)

if __name__ == "__main__":
    test_identification_methods() 