# 🚀 Asset Tracking Pro: End-to-End Real-Time System

A professional-grade system for tracking assets via a fixed camera, mapping their real-world positions onto a 2D digital map in real-time.

---

## 🏗️ System Architecture
1. **Source**: Webcam, RTSP, or Video File.
2. **Detection**: YOLOv8 (Ultralytics) identifies objects (Persons, Vehicles, Bottles, etc.).
3. **Tracking**: ByteTrack maintains persistent IDs across frames.
4. **Mapping**: 4-point Homography (Perspective Transform) converts camera pixels to map coordinates.
5. **Streaming**: FastAPI + WebSockets deliver live 30FPS data to the frontend.
6. **Viz**: React-based map with smooth-moving markers and hover tooltips.

---

## 📦 Installation & Setup

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m app.main
```
> [!TIP]
> Use `python -m app.calibration_tool` first to find your ground area coordinates!

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Explore the dashboard at `http://localhost:3000`.

---

## 📐 Calibration Guide (Critical)
To get accurate map positioning, you must calibrate the system for your specific camera angle.

1. **Run the tool**: `python -m app.calibration_tool`
2. **Click 4 points** on the ground in the camera view:
   - Point 1: Bottom-Left
   - Point 2: Bottom-Right
   - Point 3: Top-Right
   - Point 4: Top-Left
3. **Save**: Press `s` to print the coordinates.
4. **Update Config**: Copy these values into `backend/app/config.py` -> `IMAGE_POINTS`.

---

## 🎨 Object Mapping Specs
| Class | Map Color | Data Field |
|-------|-----------|------------|
| Human | Blue      | ID, Conf, Pos |
| Machine| Red      | ID, Conf, Pos |
| Vehicle| Green    | ID, Conf, Pos |
| Bottle | Yellow   | ID, Conf, Pos |

---

## ⚙️ Configuration File (`backend/app/config.py`)
- `VIDEO_SOURCE`: Change to your RTSP link or file path.
- `TARGET_CLASSES`: List of class IDs to track.
- `SHOW_DEBUG_WINDOW`: Toggle local CV2 window.
- `SMOOTHING_FACTOR`: Adjust to control jitter (0.2 - 0.6 recommended).

---

## 🚦 Verification Checklist
- [ ] Backend console shows "Connected" when frontend loads.
- [ ] CV2 window shows bounding boxes and IDs.
- [ ] Markers on Web UI move when objects move in camera.
- [ ] Hover tooltips show correct asset metadata.
