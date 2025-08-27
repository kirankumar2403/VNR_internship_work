#!/usr/bin/env python3
"""
Improved OCR Module for Luggage Identification
This module provides enhanced OCR capabilities with better preprocessing and multiple strategies.
"""

import cv2
import numpy as np
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter

# Configure Tesseract path
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def preprocess_image_for_ocr(image):
    """
    Enhanced preprocessing for better OCR results.
    """
    if image.size == 0:
        return None
    
    # Convert to PIL Image for better processing
    pil_image = Image.fromarray(image)
    
    # Enhance contrast
    enhancer = ImageEnhance.Contrast(pil_image)
    pil_image = enhancer.enhance(2.0)
    
    # Enhance sharpness
    enhancer = ImageEnhance.Sharpness(pil_image)
    pil_image = enhancer.enhance(2.0)
    
    # Convert back to numpy array
    enhanced_image = np.array(pil_image)
    
    # Convert to grayscale if not already
    if len(enhanced_image.shape) == 3:
        gray = cv2.cvtColor(enhanced_image, cv2.COLOR_RGB2GRAY)
    else:
        gray = enhanced_image
    
    # Apply multiple preprocessing techniques
    processed_images = []
    
    # Method 1: Basic thresholding
    _, thresh1 = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    processed_images.append(thresh1)
    
    # Method 2: Adaptive thresholding
    adaptive_thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    processed_images.append(adaptive_thresh)
    
    # Method 3: Inverted thresholding
    _, thresh_inv = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    processed_images.append(thresh_inv)
    
    # Method 4: Gaussian blur + thresholding
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh_blur = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    processed_images.append(thresh_blur)
    
    # Method 5: Morphological operations
    kernel = np.ones((2, 2), np.uint8)
    morph = cv2.morphologyEx(thresh1, cv2.MORPH_CLOSE, kernel)
    processed_images.append(morph)
    
    return processed_images

def ocr_with_multiple_strategies(roi):
    """
    Perform OCR using multiple preprocessing strategies and return the best result.
    """
    if roi.size == 0:
        return ""
    
    # Preprocess the image with multiple methods
    processed_images = preprocess_image_for_ocr(roi)
    
    if not processed_images:
        return ""
    
    # OCR configurations to try
    ocr_configs = [
        '--psm 6',      # Assume a uniform block of text
        '--psm 7',      # Treat the image as a single text line
        '--psm 8',      # Treat the image as a single word
        '--psm 13',     # Raw line. Treat the image as a single text line
        '--psm 6 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789',  # Alphanumeric only
    ]
    
    all_results = []
    
    for img in processed_images:
        for config in ocr_configs:
            try:
                text = pytesseract.image_to_string(img, config=config).strip()
                if text:
                    all_results.append(text)
            except Exception as e:
                print(f"OCR error with config {config}: {e}")
                continue
    
    # Return the most common result or the longest one
    if all_results:
        # Remove empty strings and normalize
        valid_results = [result for result in all_results if result.strip()]
        
        if valid_results:
            # Return the longest result (usually the most complete)
            return max(valid_results, key=len)
    
    return ""

def ocr_from_roi_enhanced(roi):
    """
    Enhanced OCR function that tries multiple approaches and returns the best result.
    """
    if roi.size == 0:
        return ""
    
    results = []
    
    # Method 1: Original OCR (often works well for simple cases)
    try:
        _, thresh = cv2.threshold(roi, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        original_result = pytesseract.image_to_string(thresh, config='--psm 6').strip()
        if original_result:
            results.append(("original", original_result))
    except Exception as e:
        print(f"Original OCR error: {e}")
    
    # Method 2: Enhanced OCR with multiple preprocessing
    enhanced_result = ocr_with_multiple_strategies(roi)
    if enhanced_result:
        results.append(("enhanced", enhanced_result))
    
    # Method 3: Simple thresholding with different PSM modes
    try:
        _, thresh_simple = cv2.threshold(roi, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        for psm in [6, 7, 8, 13]:
            try:
                simple_result = pytesseract.image_to_string(thresh_simple, config=f'--psm {psm}').strip()
                if simple_result:
                    results.append((f"simple_psm{psm}", simple_result))
            except:
                continue
    except Exception as e:
        print(f"Simple OCR error: {e}")
    
    # Choose the best result
    if results:
        # Prefer results that contain alphanumeric characters
        alphanumeric_results = [r for r in results if any(c.isalnum() for c in r[1])]
        
        if alphanumeric_results:
            # Return the longest alphanumeric result
            best_result = max(alphanumeric_results, key=lambda x: len(x[1]))
            return best_result[1]
        else:
            # Return the longest result overall
            best_result = max(results, key=lambda x: len(x[1]))
            return best_result[1]
    
    return ""

def test_ocr_accuracy():
    """
    Test function to check OCR accuracy with sample text.
    """
    print("=" * 60)
    print("OCR ACCURACY TEST")
    print("=" * 60)
    
    # Create a test image with text
    test_text = "MyLuggage123"
    
    # Create a simple test image
    img = np.ones((100, 400), dtype=np.uint8) * 255
    cv2.putText(img, test_text, (50, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    print(f"Test text: '{test_text}'")
    
    # Test original OCR
    original_result = ""
    try:
        _, thresh = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        original_result = pytesseract.image_to_string(thresh, config='--psm 6').strip()
    except Exception as e:
        print(f"Original OCR error: {e}")
    
    # Test enhanced OCR
    enhanced_result = ocr_from_roi_enhanced(img)
    
    print(f"Original OCR result: '{original_result}'")
    print(f"Enhanced OCR result: '{enhanced_result}'")
    
    # Check accuracy
    original_accuracy = "✓" if test_text in original_result else "✗"
    enhanced_accuracy = "✓" if test_text in enhanced_result else "✗"
    
    print(f"Original OCR accuracy: {original_accuracy}")
    print(f"Enhanced OCR accuracy: {enhanced_accuracy}")
    
    # Additional analysis
    print(f"\nDetailed Analysis:")
    print(f"  - Original result length: {len(original_result)}")
    print(f"  - Enhanced result length: {len(enhanced_result)}")
    print(f"  - Original contains test text: {test_text in original_result}")
    print(f"  - Enhanced contains test text: {test_text in enhanced_result}")
    
    return enhanced_result

if __name__ == "__main__":
    test_ocr_accuracy() 