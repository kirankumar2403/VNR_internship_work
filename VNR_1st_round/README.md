# Luggage Detection System

This project implements a computer vision system that can detect and track luggage items (suitcases, backpacks, handbags) using a webcam or video feed. It uses YOLOv8 for object detection and provides both visual and audio feedback.

## Features

- Real-time luggage detection using YOLOv8
- Visual feedback with bounding boxes and confidence scores
- Audio announcements when luggage is detected
- Support for both webcam and video file input
- Easy-to-use interface

## Requirements

- Python 3.8 or higher
- Webcam (for live detection) or video file
- Required Python packages (listed in requirements.txt)

## Installation

1. Clone this repository or download the source code
2. Install the required packages:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the script with default settings (webcam):
```bash
python luggage_detector.py
```

2. To use a video file instead of webcam, modify the last lines in `luggage_detector.py`:
```python
detector = LuggageDetector(use_webcam=False, video_path='path/to/your/video.mp4')
```

## Controls

- Press 'q' to quit the application
- The system will automatically announce detected luggage items every 3 seconds
- Visual feedback is provided in real-time with bounding boxes and labels

## Notes

- The system uses YOLOv8's pre-trained model which can detect various objects including suitcases, backpacks, and handbags
- Detection confidence threshold is set to 0.5 (50%)
- Audio announcements have a 3-second cooldown to prevent overwhelming feedback 