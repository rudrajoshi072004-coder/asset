import cv2
import numpy as np
from .config import IMAGE_POINTS, MAP_POINTS

class CoordinateMapper:
    def __init__(self):
        # Calculate the homography matrix
        self.matrix, _ = cv2.findHomography(IMAGE_POINTS, MAP_POINTS)
        
    def camera_to_map(self, camera_x, camera_y):
        """
        Convert camera pixel coordinates to map coordinates using homography.
        """
        point = np.array([[[camera_x, camera_y]]], dtype=np.float32)
        transformed = cv2.perspectiveTransform(point, self.matrix)
        
        map_x = float(transformed[0][0][0])
        map_y = float(transformed[0][0][1])
        
        return map_x, map_y

    def get_drawn_polygon_points(self):
        """Returns IMAGE_POINTS formatted for cv2.polylines"""
        return IMAGE_POINTS.astype(np.int32).reshape((-1, 1, 2))
