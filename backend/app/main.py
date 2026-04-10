import asyncio
import cv2
import time
import logging
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .config import VIDEO_SOURCE, BROADCAST_FPS, MAP_WIDTH, MAP_HEIGHT, HOST, PORT
from .websocket_manager import manager
from .tracker import YOLOTracker
from .calibration import CoordinateMapper
from .utils import AssetState, get_bottom_center
from .schemas import TrackingPayload, AssetLocation

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Core instances
tracker = YOLOTracker()
mapper = CoordinateMapper()
asset_states = {}  # track_id -> AssetState

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Start the background tracking task
    task = asyncio.create_task(tracking_loop())
    yield
    # Shutdown
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        logger.info("Tracking task cancelled")

app = FastAPI(lifespan=lifespan)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Asset tracking backend is running"}

@app.websocket("/ws/tracking")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

async def tracking_loop():
    """
    Main loop to read frames, track objects, and broadcast data.
    """
    cap = cv2.VideoCapture(VIDEO_SOURCE)
    if not cap.isOpened():
        logger.error(f"Cannot open video source: {VIDEO_SOURCE}")
        return

    frame_delay = 1.0 / BROADCAST_FPS
    
    while True:
        start_time = time.time()
        
        ret, frame = cap.read()
        if not ret:
            logger.warning("Frame read failed, restarting source...")
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            await asyncio.sleep(1)
            continue

        # YOLO tracking
        result = tracker.track(frame)
        
        current_assets = []
        if result is not None and result.boxes is not None:
            boxes = result.boxes
            # Ensure boxes have tracking IDs
            if hasattr(boxes, 'id') and boxes.id is not None:
                for i in range(len(boxes)):
                    track_id = int(boxes.id[i])
                    cls_id = int(boxes.cls[i])
                    conf = float(boxes.conf[i])
                    bbox = boxes.xyxy[i].tolist()  # [x1, y1, x2, y2]
                    
                    # Compute camera position (bottom center)
                    cam_x, cam_y = get_bottom_center(bbox)
                    
                    # Map to world coordinates
                    map_x, map_y = mapper.camera_to_map(cam_x, cam_y)
                    
                    # Update asset state for smoothing and speed
                    if track_id not in asset_states:
                        asset_states[track_id] = AssetState(track_id)
                    
                    smoothed_pos, speed_px, speed_map = asset_states[track_id].update(cam_x, cam_y, map_x, map_y)
                    
                    asset = AssetLocation(
                        track_id=track_id,
                        class_id=cls_id,
                        class_name=result.names[cls_id],
                        confidence=conf,
                        bbox=bbox,
                        camera_x=cam_x,
                        camera_y=cam_y,
                        map_x=smoothed_pos[0],
                        map_y=smoothed_pos[1],
                        moved=speed_map > 1.0,  # Arbitrary threshold for movement
                        speed_px=speed_px,
                        speed_map=speed_map,
                        timestamp=time.time()
                    )
                    current_assets.append(asset)

        # Build payload
        payload = TrackingPayload(
            timestamp=time.time(),
            map_width=MAP_WIDTH,
            map_height=MAP_HEIGHT,
            asset_count=len(current_assets),
            assets=current_assets
        )
        
        # Broadcast to all connected clients
        await manager.broadcast(payload.model_dump())

        # Optional Debug Window
        if SHOW_DEBUG_WINDOW:
            # Draw Calibration Polygon
            poly_pts = mapper.get_drawn_polygon_points()
            cv2.polylines(frame, [poly_pts], True, (0, 255, 255), 2)
            
            # Draw Assets
            for asset in current_assets:
                x1, y1, x2, y2 = map(int, asset.bbox)
                # Box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                # Label
                label = f"{asset.class_name} #{asset.track_id}"
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
                # Bottom-Center point
                cx, cy = int(asset.camera_x), int(asset.camera_y)
                cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)

            cv2.imshow("Camera Feedback - Asset Tracker", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Control FPS
        elapsed = time.time() - start_time
        sleep_time = max(0, frame_delay - elapsed)
        await asyncio.sleep(sleep_time)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT)
