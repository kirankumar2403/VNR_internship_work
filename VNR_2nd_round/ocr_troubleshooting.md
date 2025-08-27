# OCR Troubleshooting Guide

## Common OCR Issues and Solutions

### 1. **OCR Not Reading Text Correctly**

#### **Problem**: Text is detected but misread
**Solutions**:
- **Use the improved OCR module**: The enhanced OCR uses multiple preprocessing techniques
- **Check text quality**: Ensure text is clear, high contrast, and properly sized
- **Improve lighting**: Good, even lighting improves OCR accuracy
- **Use simple fonts**: Avoid decorative fonts, use standard fonts like Arial, Times New Roman

#### **Problem**: No text detected at all
**Solutions**:
- **Enable OCR**: Press 'o' to toggle OCR on/off during runtime
- **Check text size**: Text should be at least 20-30 pixels tall
- **Verify text contrast**: Black text on white background works best
- **Try different angles**: Sometimes slight angle changes help

### 2. **Text Label Best Practices**

#### **Optimal Text Labels**:
```
✅ GOOD:
- Black text on white background
- Clear, simple fonts (Arial, Times New Roman)
- Text size: 20-30 pixels minimum
- High contrast
- No decorative elements

❌ AVOID:
- Colored text on colored backgrounds
- Fancy/script fonts
- Very small text (< 15 pixels)
- Low contrast
- Text with shadows or effects
```

#### **Sample Text Labels**:
```
MyLuggage123
CollegeBag2024
HomeLuggage
TravelBag
```

### 3. **Testing OCR Accuracy**

#### **Step 1: Test with Sample Text**
```bash
python improved_ocr.py
```
This will test OCR accuracy with a sample image.

#### **Step 2: Create Test Labels**
1. Print or write your bag ID clearly
2. Use black marker on white paper
3. Make text at least 1 inch tall
4. Attach to a bag

#### **Step 3: Test with Application**
```bash
# Test with webcam
python main.py --bag_id "MyLuggage123" --enable_ocr

# Test with video file
python main.py --video videos/IMG_3252.MOV --bag_id "MyLuggage123" --enable_ocr
```

### 4. **Improved OCR Features**

The enhanced OCR module includes:
- **Multiple preprocessing techniques**: 5 different image processing methods
- **Various OCR configurations**: 5 different Tesseract settings
- **Image enhancement**: Contrast and sharpness improvement
- **Fallback mechanisms**: Original OCR as backup

### 5. **Environment Setup**

#### **Install Dependencies**:
```bash
pip install -r requirements.txt
```

#### **Verify Tesseract Installation**:
- Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
- Install to: `C:\Program Files\Tesseract-OCR\`
- Add to PATH or update the path in the code

#### **Check Installation**:
```bash
python -c "import pytesseract; print('Tesseract version:', pytesseract.get_tesseract_version())"
```

### 6. **Real-time OCR Tips**

#### **During Runtime**:
- Press 'o' to toggle OCR on/off
- Watch the console output for OCR results
- Try different camera angles
- Ensure good lighting

#### **Console Output Example**:
```
--- [ FRAME 15 ] ---
  [+] Detected 'Backpack'
      - Distance: 2.34 meters
      - Text Found (OCR): 'MyLuggage123'
      >>> !!! YOUR BAG IDENTIFIED !!! <<<
```

### 7. **Alternative Identification Methods**

If OCR continues to fail, try these alternatives:

#### **QR Code Method** (Most Reliable):
```bash
# Generate QR codes
python generate_qr_codes.py

# Use QR code for identification
python main.py --bag_id "MyLuggage123"
```

#### **Data Matrix Method**:
- Generate Data Matrix codes online
- Print and attach to bag
- Use same command as QR codes

### 8. **Debugging OCR Issues**

#### **Enable Verbose Output**:
The improved OCR module will show:
- Which preprocessing methods are used
- OCR configuration attempts
- Error messages if any

#### **Check Common Issues**:
1. **Tesseract not found**: Update path in code
2. **Poor image quality**: Improve lighting and text quality
3. **Text too small**: Increase text size
4. **Low contrast**: Use black text on white background

### 9. **Performance Optimization**

#### **OCR Speed vs Accuracy**:
- **Fast mode**: Use QR codes (instant recognition)
- **Balanced mode**: Use improved OCR (good accuracy, moderate speed)
- **High accuracy mode**: Use OCR with multiple preprocessing (slower but more accurate)

#### **Reduce Processing Load**:
- Use QR codes for critical identification
- Use OCR only when needed
- Toggle OCR off when not required

### 10. **Testing Checklist**

Before running the application:
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] Tesseract installed and configured
- [ ] Text label created with good contrast
- [ ] Lighting is adequate
- [ ] Camera/webcam working
- [ ] Bag ID matches exactly

### 11. **Quick Fixes**

#### **If OCR Still Doesn't Work**:
1. **Use QR codes instead**: Most reliable method
2. **Improve text quality**: Print instead of handwriting
3. **Better lighting**: Add more light sources
4. **Larger text**: Make text bigger and clearer
5. **Simple fonts**: Use standard fonts only

#### **Emergency Workaround**:
```bash
# Disable OCR and use only QR codes
python main.py --bag_id "MyLuggage123"
# (Don't use --enable_ocr flag)
```

### 12. **Getting Help**

If you continue to have OCR issues:
1. Check the console output for error messages
2. Verify Tesseract installation
3. Test with the sample QR codes first
4. Try the improved OCR test: `python improved_ocr.py`
5. Ensure all dependencies are installed correctly

Remember: **QR codes are the most reliable identification method** and should be your primary choice for important luggage identification. 