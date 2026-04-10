import time
import math
from .config import MAP_WIDTH, MAP_HEIGHT, SMOOTHING_FACTOR

class AssetState:
    def __init__(self, track_id):
        self.track_id = track_id
        self.last_camera_pos = None
        self.last_map_pos = None
        self.smoothed_map_pos = None
        self.last_time = time.time()
        self.history = []  # List of (map_x, map_y)

    def update(self, cam_x, cam_y, map_x, map_y):
        now = time.time()
        dt = now - self.last_time
        
        # Clamp map coordinates
        map_x = max(0, min(MAP_WIDTH, map_x))
        map_y = max(0, min(MAP_HEIGHT, map_y))

        # Smoothing
        if self.smoothed_map_pos is None:
            self.smoothed_map_pos = (map_x, map_y)
        else:
            prev_x, prev_y = self.smoothed_map_pos
            self.smoothed_map_pos = (
                prev_x * SMOOTHING_FACTOR + map_x * (1 - SMOOTHING_FACTOR),
                prev_y * SMOOTHING_FACTOR + map_y * (1 - SMOOTHING_FACTOR)
            )

        # Speed calculation
        speed_px = 0
        speed_map = 0
        if self.last_camera_pos and dt > 0:
            dist_px = math.sqrt((cam_x - self.last_camera_pos[0])**2 + (cam_y - self.last_camera_pos[1])**2)
            dist_map = math.sqrt((map_x - self.last_map_pos[0])**2 + (map_y - self.last_map_pos[1])**2)
            speed_px = dist_px / dt
            speed_map = dist_map / dt

        self.last_camera_pos = (cam_x, cam_y)
        self.last_map_pos = (map_x, map_y)
        self.last_time = now
        
        # Add to history (max 30 points)
        self.history.append(self.smoothed_map_pos)
        if len(self.history) > 30:
            self.history.pop(0)

        return self.smoothed_map_pos, speed_px, speed_map

def get_bottom_center(bbox):
    """Get the bottom-center point of a bounding box [x1, y1, x2, y2]"""
    x1, y1, x2, y2 = bbox
    return (x1 + x2) / 2, y2
