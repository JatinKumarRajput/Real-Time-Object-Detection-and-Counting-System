# Real-Time Object Detection and Counting System

The implementation for the complete end-to-end Object Detection and Counting System is now complete! I have set up the project locally in your workspace.

## What was built

We've constructed a real-time computer vision pipeline utilizing modern deep learning techniques via YOLOv8. Here's how it all comes together:

- **Object Detection (`main.py`)**: Harnesses Ultralytics YOLOv8 for rapid object detection natively built for real-time video streaming, capable of achieving high FPS. 
- **Object Tracking**: Uses Ultralytics' integrated tracker (either BoT-SORT or ByteTrack under the hood) which persists unique IDs to detected bounding boxes across sequential frames.
- **Counting Logic (`tracker.py`)**:
    - Defines a geometric virtual line.
    - Stores the historical positions vector for each object ID.
    - Computes vector segment intersections to determine when an object crosses the line.
    - Ensures each object ID is only counted once by caching `counted_ids`.
- **Visualization (`utils/utils.py`)**: Renders beautifully distinct bounding boxes, IDs, labels, FPS statistics, and object counts in real-time.

## Setup & Testing Instructions

You can now test this locally. 

### 1. Install Dependencies
Open a terminal in your project directory `Real-Time Object Detection and Counting System` and run:
```bash
pip install -r requirements.txt
```

### 2. Run the Script
To run with your webcam (default):
```bash
python main.py
```

To run with a generic video file, simply use the `--source` argument:
```bash
python main.py --source "path/to/your/video.mp4"
```

## Educational Breakdown

> [!NOTE]
> Keep this section handy if you need to explain the concepts during an interview or presentation.

1. **How YOLO works**: "You Only Look Once" is a single-stage detector. It divides the image into a grid. Each grid cell predicts bounding boxes, confidence for those boxes, and class probabilities simultaneously. This makes it extremely fast.
2. **How Object Tracking works**: The system associates YOLO's frame-by-frame independent detections into "tracks". It typically uses matching algorithms (like the Hungarian Algorithm) to optimize IoU (Intersection over Union) and uses a Kalman Filter to predict the object's next position.
3. **How Counting works**: I implemented a vector cross-product math model. If the line segment connected from an object's position at time $(t-1)$ to time $t$ cross the counting line segment, our logic registers it as a crossing event and updates the dictionary count.

Enjoy exploring and testing the codebase! Let me know if you would like me to add any additional features like saving the output video file.
