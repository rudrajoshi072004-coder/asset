from pydantic import BaseModel
from typing import List, Optional

class AssetLocation(BaseModel):
    track_id: int
    class_id: int
    class_name: str
    confidence: float
    bbox: List[float]  # [x1, y1, x2, y2]
    camera_x: float
    camera_y: float
    map_x: float
    map_y: float
    moved: bool
    speed_px: float
    speed_map: float
    timestamp: float

class TrackingPayload(BaseModel):
    type: str = "tracking_update"
    timestamp: float
    map_width: int
    map_height: int
    asset_count: int
    assets: List[AssetLocation]

class SystemStatus(BaseModel):
    status: str
    message: str
