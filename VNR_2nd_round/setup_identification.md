# User Identification Setup Guide

## Overview
This application can identify your specific luggage using three methods:
1. **QR Codes** - Most reliable and fast
2. **Data Matrix Codes** - Alternative to QR codes
3. **OCR Text Recognition** - Reads printed text on your bag

## Setup Instructions

### Method 1: QR Code Identification (Recommended)

1. **Generate a QR Code** with your unique identifier:
   - Use any online QR code generator
   - Create QR code with text: `MyLuggage123` (or your preferred ID)
   - Print it and attach to your bag

2. **Run the application:**
   ```bash
   python main.py --video videos/IMG_3252.MOV --bag_id "MyLuggage123"
   ```

### Method 2: Data Matrix Code Identification

1. **Generate a Data Matrix Code** with your unique identifier:
   - Use online Data Matrix generators
   - Create code with text: `MyLuggage123`
   - Print and attach to your bag

2. **Run the application:**
   ```bash
   python main.py --video videos/IMG_3252.MOV --bag_id "MyLuggage123"
   ```

### Method 3: OCR Text Recognition

1. **Create a text label** for your bag:
   - Print or write: `MyLuggage123` (or your preferred ID)
   - Make sure text is clear and readable
   - Attach to your bag in a visible location

2. **Run the application with OCR enabled:**
   ```bash
   python main.py --video videos/IMG_3252.MOV --bag_id "MyLuggage123" --enable_ocr
   ```

## Sample QR Codes

Here are some sample QR codes you can use for testing:

### Sample 1: "MyLuggage123"
```
https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=MyLuggage123
```

### Sample 2: "CollegeBag2024"
```
https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=CollegeBag2024
```

### Sample 3: "HomeLuggage"
```
https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=HomeLuggage
```

## Testing at Home/College

### Home Testing:
1. Print one of the sample QR codes above
2. Attach it to a bag or luggage item
3. Run the application with webcam:
   ```bash
   python main.py --bag_id "MyLuggage123"
   ```
4. Point your camera at the bag with the QR code

### College Testing:
1. Create a unique identifier for your college bag
2. Generate a QR code with that identifier
3. Attach it to your college bag
4. Test in different lighting conditions

## Command Examples

### Basic Testing:
```bash
python main.py --video videos/IMG_3252.MOV --bag_id "MyLuggage123"
```

### With OCR Enabled:
```bash
python main.py --video videos/IMG_3252.MOV --bag_id "MyLuggage123" --enable_ocr
```

### Webcam Testing:
```bash
python main.py --bag_id "MyLuggage123"
```

## Features When Your Bag is Identified

When the system finds your bag, it will:
1. **Display a green "!!! YOUR BAG !!!" text** on the video
2. **Announce via text-to-speech**: "Your bag has been detected at X.XX meters"
3. **Show distance** to your bag
4. **Count detections** in the final summary

## Troubleshooting

### QR Code Not Detected:
- Ensure good lighting
- Keep QR code clearly visible
- Avoid blurry camera movement
- Make sure QR code is not too small

### OCR Not Working:
- Press 'o' to toggle OCR on/off
- Ensure text is clear and readable
- Good lighting improves OCR accuracy
- Text should be in a contrasting color

### No Bags Detected:
- Check if bags are in frame
- Ensure bags are clearly visible
- Try different angles
- Check lighting conditions

## Advanced Usage

### Multiple Bag IDs:
You can test with different bag IDs by changing the `--bag_id` parameter:
```bash
python main.py --video videos/IMG_3252.MOV --bag_id "CollegeBag"
python main.py --video videos/IMG_3252.MOV --bag_id "TravelLuggage"
python main.py --video videos/IMG_3252.MOV --bag_id "Backpack2024"
```

### Real-time Controls:
- Press `q` to quit
- Press `o` to toggle OCR on/off
- The system will automatically detect and identify your bag 