# Real-Time Object Detection and Counting System

This project is an end-to-end Python application that performs real-time object detection and counting using **YOLOv8** and **OpenCV**. It includes built-in tracking (powered by Ultralytics' ByteTrack/BoT-SORT) to uniquely identify objects and count them as they cross a specified virtual line.

## Features
- **Real-Time Detection:** Uses YOLOv8 (nano model by default) for high-FPS inference.
- **Robust Tracking:** Assigns unique IDs to objects to ensure they are not counted multiple times.
- **Line Crossing Logic:** Counts objects (by class) when their center point passes a defined virtual line.
- **On-Screen Display:** Renders bounding boxes, object IDs, confidence scores, an FPS counter, and per-class total counts.

## System Architecture

1. **YOLOv8 (You Only Look Once):** A state-of-the-art, single-stage object detection model. It processes the entire image in a single forward pass, predicting bounding boxes and class probabilities simultaneously, making it incredibly fast and suitable for real-time applications.
2. **Object Tracking:** We utilize the `.track` method from the `ultralytics` package to enable temporal consistency. The tracker matches detections across consecutive frames to maintain persistent IDs.
3. **Counting Logic:** We define a line `(x1, y1)` to `(x2, y2)`. We store the center point of each tracked object at step $t-1$ and step $t$. By applying vector cross-product math, we detect if the line segment connecting the object's previous and current positions intersects the virtual counting line. When an intersection occurs, the counter increments for that object's class, and its ID is marked as "counted" to avoid double-counting.

## Project Structure
- `main.py`: Entry point. Connects to the webcam/video, runs YOLO, handles frame visualization.
- `tracker.py`: Contains the `LineCounter` class, which processes track histories to calculate line intersections.
- `utils/utils.py`: Helper functions to cleanly draw bounding boxes, labels, and the info HUD (Heads Up Display).
- `requirements.txt`: Python package dependencies.
- `models/`: Suggested folder to keep model weights (e.g., `yolov8n.pt` will auto-download).

## Setup Instructions

### 1. Prerequisites
Ensure you have Python 3.8+ installed. It's recommended to create a virtual environment:
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
By default, the script connects to your primary webcam (`source=0`):
```bash
python main.py
```

To run on a specific video file:
```bash
python main.py --source "path/to/video.mp4"
```

To change the coordinates of the counting line:
```bash
# Line argument format: x1 y1 x2 y2
python main.py --line 200 400 1000 400
```

## Challenges and Solutions
- **Double Counting:** A common issue where a single object crossing the line flickers back and forth or slows down on the line.
  *Solution:* Maintained a set of `counted_ids` so each tracked ID is only counted once.
- **Tracking Loss:** ID switches can occur if an object is occluded. 
  *Solution:* Utilizing high-quality MOT (Multi-Object Tracking) trackers built into Ultralytics rather than pure IoU tracking greatly mitigates this issue.

---
**Enjoy building and experimenting with Computer Vision!**
