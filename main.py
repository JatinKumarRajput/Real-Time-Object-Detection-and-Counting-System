import cv2
import time
import argparse
from ultralytics import YOLO
from utils.utils import draw_boxes, draw_info
from tracker import LineCounter

def parse_args():
    parser = argparse.ArgumentParser(description="Real-Time Object Detection and Counting")
    parser.add_argument("--source", type=str, default="0", help="Video source (0 for webcam or path to mp4)")
    parser.add_argument("--model", type=str, default="yolov8n.pt", help="Path to YOLOv8 model")
    parser.add_argument("--line", type=int, nargs=4, default=[100, 300, 1180, 300], 
                        help="Line coordinates as x1 y1 x2 y2")
    return parser.parse_args()

def main():
    args = parse_args()

    # Determine source
    source = 0 if args.source == "0" else args.source
    
    # Initialize video capture
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        print(f"Error: Could not open video source {args.source}")
        return

    # Load YOLOv8 model
    print(f"Loading model: {args.model}")
    model = YOLO(args.model)
    class_names = model.names

    # Define the counting line
    line_start = (args.line[0], args.line[1])
    line_end = (args.line[2], args.line[3])
    
    # Initialize Counter
    counter = LineCounter(line_start, line_end, class_names)

    # Calculate FPS
    prev_time = 0
    
    print("Starting video loop. Press 'q' to exit.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("End of stream or cannot read frame.")
            break
            
        # Optional: Resize frame for performance/consistency
        frame = cv2.resize(frame, (1280, 720))
        
        # Run YOLO inference with tracking
        # persist=True tells the tracker to keep ids across frames
        results = model.track(frame, persist=True, verbose=False)
        
        # Update counts
        counts = counter.update(results)
        
        # Draw outputs
        frame = draw_boxes(frame, results, class_names)
        
        # FPS calculation
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if prev_time > 0 else 0
        prev_time = curr_time
        
        frame = draw_info(frame, counts, fps, (line_start, line_end))
        
        # Display the resulting frame
        cv2.imshow("Real-Time Object Detection and Counting", frame)
        
        # Exit on 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Clean up
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
