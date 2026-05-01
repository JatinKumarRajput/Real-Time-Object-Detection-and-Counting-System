class LineCounter:
    def __init__(self, start_point, end_point, class_names):
        """
        Initializes the LineCounter.
        start_point: (x, y) tuple for the start of the line
        end_point: (x, y) tuple for the end of the line
        """
        self.start_point = start_point
        self.end_point = end_point
        self.class_names = class_names
        
        # Keep track of objects that have been counted
        self.counted_ids = set()
        
        # Store previous positions to determine direction
        self.track_history = {}
        
        # Counts per class
        self.counts = {name: 0 for name in class_names.values()}

    def _ccw(self, A, B, C):
        """Helper to determine if three points are listed in a counterclockwise order."""
        return (C[1] - A[1]) * (B[0] - A[0]) > (B[1] - A[1]) * (C[0] - A[0])

    def _intersect(self, A, B, C, D):
        """Returns True if line segment 'AB' and line segment 'CD' intersect."""
        return self._ccw(A, C, D) != self._ccw(B, C, D) and self._ccw(A, B, C) != self._ccw(A, B, D)

    def update(self, results):
        """
        Updates counts based on current tracking results.
        results: ultralytics Results object
        """
        for result in results:
            boxes = result.boxes
            if boxes.id is None:
                continue # No tracking IDs available
                
            for i, box in enumerate(boxes):
                track_id = int(box.id[0])
                cls = int(box.cls[0])
                cls_name = self.class_names.get(cls, "Unknown")
                
                # Get the center point of the bounding box
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
                current_point = (cx, cy)
                
                # Initialize history for this track_id if not present
                if track_id not in self.track_history:
                    self.track_history[track_id] = current_point
                    continue
                
                prev_point = self.track_history[track_id]
                
                # Check for intersection with the counting line
                if track_id not in self.counted_ids:
                    if self._intersect(self.start_point, self.end_point, prev_point, current_point):
                        self.counts[cls_name] += 1
                        self.counted_ids.add(track_id)
                
                # Update history
                self.track_history[track_id] = current_point
                
        return self.counts

