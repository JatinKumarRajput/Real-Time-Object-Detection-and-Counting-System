import cv2

def draw_boxes(frame, results, class_names):
    """
    Draws bounding boxes and labels on the frame.
    """
    for result in results:
        boxes = result.boxes
        for box in boxes:
            # Bounding box
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            # Confidence
            conf = float(box.conf[0])
            # Class Name
            cls = int(box.cls[0])
            label = f"{class_names[cls]} {conf:.2f}"
            
            # Tracker ID if available
            track_id = -1
            if box.id is not None:
                track_id = int(box.id[0])
                label = f"ID: {track_id} " + label
            
            # Draw box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
            
            # Draw label
            cv2.putText(frame, label, (x1, max(10, y1 - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

    return frame

def draw_info(frame, counts, fps, line_pts):
    """
    Draws the counting line and system info on the frame.
    """
    # Draw line
    cv2.line(frame, line_pts[0], line_pts[1], (0, 0, 255), 3)
    cv2.putText(frame, 'Counting Line', (line_pts[0][0], line_pts[0][1] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    
    # Draw FPS
    cv2.putText(frame, f"FPS: {fps:.2f}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    # Draw Counters
    y = 80
    for cls_name, count in counts.items():
        cv2.putText(frame, f"{cls_name} Count: {count}", (20, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        y += 35
        
    return frame
