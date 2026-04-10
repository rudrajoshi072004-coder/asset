import os
import numpy as np

# ==========================================
# 📐 CAMERA & SOURCE CONFIG
# ==========================================
# 0 for webcam, or use "rtsp://..." or "path/to/video.mp4"
VIDEO_SOURCE = 0 

# ==========================================
# 🧠 YOLO & TRACKING CONFIG
# ==========================================
YOLO_MODEL_PATH = "yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.45

# person: 0, bottle: 39, car: 2, truck: 7, bus: 5, motorcycle: 3
# Note: 'machine' is often mapped to other COCO classes or requires custom training.
# For this prototype, we'll map common assets.
TARGET_CLASSES = [0, 39, 2, 7, 5, 3] 

# ==========================================
# 🗺️ MAP & CALIBRATION CONFIG
# ==========================================
MAP_WIDTH = 800
MAP_HEIGHT = 600

# !!! USER MUST CHANGE THESE POINTS FOR REAL SETUP !!!
# These 4 points in the CAMERA IMAGE correspond to Ground corners.
IMAGE_POINTS = np.array([
    [150, 450],  # Bottom-Left
    [500, 450],  # Bottom-Right
    [450, 250],  # Top-Right
    [200, 250]   # Top-Left
], dtype=np.float32)

# These are the corresponding points on the 2D MAP.
MAP_POINTS = np.array([
    [0, MAP_HEIGHT],         # Bottom-Left
    [MAP_WIDTH, MAP_HEIGHT],  # Bottom-Right
    [MAP_WIDTH, 0],           # Top-Right
    [0, 0]                    # Top-Left
], dtype=np.float32)

# ==========================================
# ⚙️ SYSTEM & SMOOTHING
# ==========================================
SMOOTHING_FACTOR = 0.4  # 0.0 (smooth) to 1.0 (raw)
BROADCAST_FPS = 30
SHOW_DEBUG_WINDOW = True # Backend camera preview with boxes/trails

# Web Server
HOST = "0.0.0.0"
PORT = 8000
WS_URL = f"ws://localhost:{PORT}/ws/tracking"
