import cv2
from ultralytics import YOLO
from .config import YOLO_MODEL_PATH, CONFIDENCE_THRESHOLD, TARGET_CLASSES

class YOLOTracker:
    def __init__(self):
        self.model = YOLO(YOLO_MODEL_PATH)
        self.classes = TARGET_CLASSES

    def track(self, frame):
        """
        Run YOLO tracking on a frame.
        """
        # Built-in tracking (ByteTrack)
        results = self.model.track(
            source=frame,
            persist=True,
            conf=CONFIDENCE_THRESHOLD,
            classes=self.classes,
            tracker="bytetrack.yaml",
            verbose=False
        )
        
        return results[0] if results else None
