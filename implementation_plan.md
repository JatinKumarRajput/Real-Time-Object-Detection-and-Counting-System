# Real-Time Object Detection and Counting System

This project implements a complete pipeline for object detection, tracking, and counting using YOLOv8, OpenCV, and ByteTrack/SORT logic.

## User Review Required

> [!IMPORTANT]
> - By default, I propose using the lightweight `yolov8n.pt` for real-time performance.
> - For tracking, I'll integrate `ultralytics`'s built-in tracker (like ByteTrack or BoT-SORT) as it's highly robust, easy to integrate, and optimized for YOLOv8. Is using Ultralytics' built-in tracking acceptable, or do you strictly need a custom standalone SORT/DeepSORT implementation?

## Proposed Changes

### Core System Structure

#### [NEW] main.py
The entry point of the system. Handles argument parsing (webcam or video), initializes the YOLO model, processes frames from OpenCV, calls the tracker, evaluates line crossing for counting, and displays the result text, bounding boxes, IDs, and paths.

#### [NEW] tracker.py
Utilities to manage defining the region of interest (ROI) line, calculating whether a bounding box passed the line to update counts, and keeping track of the crossed object IDs to avoid multi-counting.

#### [NEW] models/.gitkeep
Directory to store models (e.g. `yolov8n.pt` downloaded automatically).

#### [NEW] utils/__init__.py
#### [NEW] utils/utils.py
For drawing functions (bounding boxes, custom labels, FPS text) and other helper logic.

#### [NEW] requirements.txt
Dependencies: `ultralytics`, `opencv-python`, `numpy`, etc.

#### [NEW] README.md
Detailed breakdown of how the system (YOLOv8 + Tracking + Counting) works and steps to run the code.

## Open Questions

1. Do you have a specific video file you want to use for testing, or should I write the code to use the webcam by default? (I will provide webcam functionality by default)
2. Are we counting specific classes (e.g. only persons and cars), or all detected objects? Default is to count anything the YOLO model detects.

## Verification Plan

### Automated Tests
- N/A for this real-time visual system.

### Manual Verification
- Run `python main.py` and verify webcam feed opens, boxes are drawn around detected items with unique IDs, and crossing a predefined line increases the counter.
- I will explain how you can test this on your local machine using a webcam or sample video.
