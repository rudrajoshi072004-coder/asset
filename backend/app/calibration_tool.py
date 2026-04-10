import cv2
import numpy as np
import time
from .config import VIDEO_SOURCE, IMAGE_POINTS

def run_calibration_tool():
    """
    Interactive tool to pick 4 points on the camera frame.
    1. Click 4 points in order: Bottom-Left, Bottom-Right, Top-Right, Top-Left.
    2. Press 's' to save (prints to console).
    3. Press 'q' to quit.
    """
    cap = cv2.VideoCapture(VIDEO_SOURCE)
    points = []

    def mouse_callback(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            if len(points) < 4:
                points.append([x, y])
                print(f"Point {len(points)} captured: [{x}, {y}]")

    cv2.namedWindow("Calibration Tool")
    cv2.setMouseCallback("Calibration Tool", mouse_callback)

    print("\n--- CALIBRATION TOOL ---")
    print("Click 4 points in order: Bottom-Left, Bottom-Right, Top-Right, Top-Left")
    print("Press 's' to print final points, 'c' to clear, 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Draw current points
        for idx, pt in enumerate(points):
            cv2.circle(frame, (pt[0], pt[1]), 5, (0, 255, 0), -1)
            cv2.putText(frame, str(idx+1), (pt[0]+10, pt[1]+10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Draw polygon if 4 points selected
        if len(points) == 4:
            pts = np.array(points, np.int32).reshape((-1, 1, 2))
            cv2.polylines(frame, [pts], True, (255, 255, 0), 2)

        cv2.imshow("Calibration Tool", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('c'):
            points = []
            print("Points cleared.")
        elif key == ord('s'):
            if len(points) == 4:
                print("\nCopy these points to config.py -> IMAGE_POINTS:")
                print("IMAGE_POINTS = np.array([")
                for p in points:
                    print(f"    {p},")
                print("], dtype=np.float32)")
            else:
                print("Please select 4 points first!")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_calibration_tool()
