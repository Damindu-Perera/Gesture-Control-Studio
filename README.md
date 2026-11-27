<div align="center">

<img src="assets/gesture-control-studio-banner.png" alt="Gesture Control Studio banner" width="100%" />

# 🤖 Gesture Control Studio

### Real-Time Hand Tracking · Gesture Recognition · Desktop Automation

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?logo=opencv&logoColor=white)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-4285F4?logo=google&logoColor=white)](https://mediapipe.dev/)
[![Qt](https://img.shields.io/badge/PySide6-Desktop%20UI-41CD52?logo=qt&logoColor=white)](https://www.qt.io/)
[![NumPy](https://img.shields.io/badge/NumPy-Calculations-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-informational)](LICENSE)

**Control your computer using only your hands and a webcam.**

</div>

---

## 📌 Overview

Gesture Control Studio is a Python-based computer-vision desktop application that detects and tracks hand landmarks in real time, counts fingers, recognizes hand gestures, and maps stable gestures to computer actions. It combines a live camera dashboard with mouse, keyboard, media, volume, and presentation controls.

The project explores human-computer interaction (HCI), computer vision, gesture recognition, desktop automation, real-time processing, and modular software architecture.

> **Platform note:** The GUI and vision pipeline are Python-based. Desktop automation and audio-control integrations are designed primarily for Windows.

---

## ✨ Features

- 📷 Live webcam feed with hand landmark overlays
- 🖐️ Hand detection, tracking, and handedness information
- 🔢 Finger counting from **0–10** using one or two hands
- 🤟 Library of **18 gesture patterns**
- 🧊 Gesture and finger-count stabilization to reduce flickering
- 🖥️ PySide6 dashboard for live status and monitoring
- 🖱️ Mouse mode: cursor movement, left/right click, double click, and drag
- ⌨️ Keyboard mode: Enter, Escape, Backspace, Space, and Tab
- 🔊 Computer-control mode: volume up/down, mute, and media playback
- 📊 Presentation mode: next/previous slide, start slideshow, and black screen
- 🧾 Action history
- ⚡ FPS and processing-time monitoring
- ⏸️ Pause/resume, reset, history clearing, and camera cleanup

---

## 🖼️ Screenshots & Demonstrations

> **Add your own screenshots and demo recordings here as you test the final application.** The README is prepared for these assets.


| Dashboard | Hand Tracking | Gesture / Control Mode |
|---|---|---|
| `assets/dashboard.png` | `assets/hand-tracking.png` | `assets/control-mode.png` |


### Demo GIFs

Add short GIF recordings to the `assets/` folder and update these paths:

- `assets/demo-hand-tracking.gif` — live hand detection and landmarks
- `assets/demo-mouse-control.gif` — mouse movement and clicking
- `assets/demo-presentation-control.gif` — presentation gestures

Example Markdown to display a GIF:

```markdown
![Mouse Control Demo](assets/demo-mouse-control.gif)
```

---

## 🧰 Technology Stack

| Technology / Tool | Role in the project |
|---|---|
| **Python** | Core application, processing pipeline, and module integration |
| **OpenCV** | Webcam access, image/frame handling, image processing, and overlays |
| **MediaPipe** | Hand detection and 21-point hand landmark tracking |
| **NumPy** | Landmark geometry and numerical operations |
| **PySide6 / Qt** | Desktop dashboard and UI components |
| **Matplotlib** | Supporting visualization and experimentation |
| **Pynput** | Keyboard and mouse automation |
| **PyCAW** | Windows system audio volume and mute controls |
| **Comtypes** | Windows COM integration used by audio controls |
| **Git** | Version control |
| **GitHub** | Source-code hosting and project documentation |
| **Virtual Environment (`venv`)** | Isolated Python dependency management |
| **Visual Studio Code / IDE** | Development and debugging |
| **Webcam** | Input device for real-time hand tracking |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    CAM[Webcam] --> CV[OpenCV Frame Capture]
    CV --> DET[Hand Detector / Tracker]
    DET --> LM[Hand Landmarks + Handedness]
    LM --> QUALITY[Landmark Quality Assessment]
    QUALITY --> FC[Finger Counter]
    FC --> CS[Count Stabilizer]
    LM --> GR[Gesture Recognition]
    GR --> GS[Gesture Stabilizer]
    CS --> DATA[Stable Hand / Gesture Data]
    GS --> DATA
    DATA --> AC[Gesture Action Controller]
    AC --> MODE[Mode Controller]
    MODE --> MOUSE[Mouse Controls]
    MODE --> KEY[Keyboard Controls]
    MODE --> COMPUTER[Volume / Media Controls]
    MODE --> PRES[Presentation Controls]
    DATA --> PERF[Performance Monitor]
    AC --> HISTORY[Action History]
    DATA --> UI[PySide6 Dashboard]
    PERF --> UI
    HISTORY --> UI
```

### 🔄 Real-Time Processing Flow

```mermaid
flowchart TD
    START([Start Application]) --> INIT[Initialize UI, camera and modules]
    INIT --> CAM{Camera available?}
    CAM -->|No| ERROR[Display camera error]
    CAM -->|Yes| FRAME[Capture frame]
    FRAME --> DETECT[Detect and track hands]
    DETECT --> FOUND{Hand detected?}
    FOUND -->|No| EMPTY[Update no-hand state]
    FOUND -->|Yes| LAND[Extract landmarks and handedness]
    LAND --> QUALITY[Evaluate landmark quality]
    QUALITY --> COUNT[Calculate finger count]
    COUNT --> COUNTSTAB[Stabilize finger count]
    LAND --> RECOG[Recognize gesture]
    RECOG --> GESTSTAB[Stabilize gesture]
    COUNTSTAB --> UPDATE[Update dashboard]
    GESTSTAB --> ACTION[Dispatch valid action]
    ACTION --> HIST[Record action]
    EMPTY --> METRICS[Update FPS and timing]
    UPDATE --> METRICS
    HIST --> METRICS
    METRICS --> STOP{Stop requested?}
    STOP -->|No| FRAME
    STOP -->|Yes| CLEAN[Release camera and controls]
    CLEAN --> END([Exit])
```

### 🎮 Gesture-to-Action Routing

```mermaid
flowchart LR
    STABLE[Stable Gesture] --> MODE{Active Mode}
    MODE -->|Normal| ACTIVATE[Activate a mode]
    MODE -->|Mouse| MOUSE[Mouse Action]
    MODE -->|Keyboard| KEYBOARD[Keyboard Action]
    MODE -->|Computer| PC[Volume / Media Action]
    MODE -->|Presentation| SLIDE[Presentation Action]
    ACTIVATE --> SET[Set active mode]
    MOUSE --> EXEC[Execute Action]
    KEYBOARD --> EXEC
    PC --> EXEC
    SLIDE --> EXEC
    EXEC --> LOG[Action History]
```

---

## 🧠 Recognition Pipeline

1. **Frame capture:** OpenCV captures a frame from the selected webcam.
2. **Hand detection:** MediaPipe detects hands and returns hand landmarks.
3. **Tracking:** Hand landmarks and handedness are used to describe the detected hand(s).
4. **Landmark quality:** The quality module checks whether tracking information is usable.
5. **Finger counting:** Finger-count logic calculates extended fingers.
6. **Count stabilization:** A stabilizer reduces unstable count changes.
7. **Gesture recognition:** The gesture recognizer classifies the hand configuration.
8. **Gesture stabilization:** The recognized gesture is stabilized before actions are triggered.
9. **Action dispatch:** The action controller maps the stable gesture to an action based on the active mode.
10. **Dashboard update:** The UI displays the camera image, tracking data, gesture, mode, history, and performance metrics.

---

## ✋ Gesture Control Cheat Sheet

### Mode Activation — Normal Mode

| Gesture | Action |
|---|---|
| 🤟 **I Love You** | Enter Computer Control Mode |
| 🤙 **Call Me** | Enter Presentation Mode |
| 🖐️ **Four Fingers** | Enter Mouse Mode |
| 🖖 **Three Fingers** | Enter Keyboard Mode |

**Open Palm** exits the active control mode and returns to Normal Mode.

### 🖱️ Mouse Mode

| Gesture | Action |
|---|---|
| ☝️ **Pointing** | Move cursor |
| ✌️ **Peace** | Left click |
| 🤘 **Rock** | Right click |
| 🖖 **Three Fingers** | Double click |
| ✊ **Fist** | Toggle drag (hold/release) |
| 🖐️ **Open Palm** | Exit Mouse Mode |

### ⌨️ Keyboard Mode

| Gesture | Action |
|---|---|
| ✌️ **Peace** | Enter |
| 🤘 **Rock** | Escape |
| ☝️ **Pointing** | Backspace |
| ✊ **Fist** | Space |
| 🤟 **I Love You** | Tab |
| 🖐️ **Open Palm** | Exit Keyboard Mode |

### 🔊 Computer Control Mode

| Gesture | Action |
|---|---|
| ✌️ **Peace** | Volume Up |
| 🤘 **Rock** | Volume Down |
| ✊ **Fist** | Toggle Mute |
| ☝️ **Pointing** | Play / Pause |
| 🤟 **I Love You** | Next Track |
| 🖖 **Three Fingers** | Previous Track |
| 🖐️ **Open Palm** | Exit Computer Control Mode |

### 📊 Presentation Mode

| Gesture | Action |
|---|---|
| ✌️ **Peace** | Next slide |
| 🤘 **Rock** | Previous slide |
| ☝️ **Pointing** | Start slideshow (F5) |
| ✊ **Fist** | Toggle black screen (B) |
| 🖐️ **Open Palm** | Exit Presentation Mode |

---

## 📁 Project Structure

```text
Gesture-Control-Studio/
├── assets/
│   ├── gesture-control-studio-banner.png
│   ├── dashboard.png                 # Add screenshot
│   ├── hand-tracking.png             # Add screenshot
│   ├── control-mode.png              # Add screenshot
│   └── demo-*.gif                    # Add GIF demos
├── main.py                            # PySide6 dashboard entry point
├── main_legacy.py                     # Legacy OpenCV application
├── config.py                           # Configuration
├── hand_detector.py                    # Hand detection
├── hand_tracker.py                     # Tracking and landmark processing
├── landmark_quality.py                 # Landmark quality checks
├── finger_counter.py                   # Finger-count logic
├── count_stabilizer.py                 # Count stabilization
├── gesture_recognition.py              # Gesture classification
├── gesture_stabilizer.py               # Gesture stabilization
├── gesture_actions.py                  # Gesture/action mappings
├── gesture_action_controller.py         # Action dispatch and mode logic
├── mouse_control.py                    # Mouse automation
├── keyboard_control.py                 # Keyboard automation
├── computer_control.py                 # Computer-control mode
├── system_controls.py                  # System controls
├── media_control.py                    # Media actions
├── presentation_control.py              # Presentation actions
├── action_history.py                   # Action history
├── performance_monitor.py               # FPS and performance metrics
├── stage_profiler.py                   # Processing-stage profiling
├── tests/                               # Project tests
├── requirements.txt                      # Dependencies
├── README.md
└── .gitignore
```

> Adjust the tree above if your repository's actual module names or folders differ.

---

## ⚙️ Requirements

- Windows 10/11 recommended for the system-control integrations
- Python version compatible with your installed MediaPipe release (Python 3.10–3.12 recommended)
- Webcam or USB camera
- Git
- Internet connection for installing dependencies

---

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Damindu-Perera/human-finger-recognition.git
cd human-finger-recognition
```

### 2. Create a virtual environment

**Git Bash:**

```bash
python -m venv venv
source venv/Scripts/activate
```

**PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify important dependencies

```bash
python -c "import cv2, mediapipe, numpy, matplotlib, PySide6; print('Dependencies verified')"
```

### 5. Run the application

```bash
python main.py
```

> Use `main_legacy.py` only if you want to launch the preserved legacy application.

---

## 🧪 Testing

Run the project's tests using the test framework configured in the repository. If the project uses `pytest`:

```bash
python -m pytest -v
```

For a focused test file, run:

```bash
python -m pytest tests/ -v
```

Test the full application with your webcam and Windows desktop to validate camera detection, gestures, and system-control actions. Hardware-dependent and Windows-specific integrations may require manual testing.

---

## 📈 Performance Monitoring

The dashboard includes performance information such as:

- Frames per second (FPS)
- Frame-processing time
- Processing-stage timing where available
- Hand-detection and tracking status

Performance depends on the camera, lighting, hardware, resolution, and MediaPipe processing.

---

## 🔐 Safety & Usage Notes

- Use the application in a clear workspace with enough room to move your hands.
- Test actions in a safe environment before using gestures to control important applications.
- Avoid accidental mouse/keyboard actions by keeping gestures visible and deliberate.
- Be aware that automation can interact with the currently focused application.
- Camera access is required while the application is running.
- Windows-specific controls may not work on other operating systems without adaptation.

---

## 🛣️ Future Improvements

- Add configurable gesture mappings
- Add gesture-training or custom gesture support
- Improve robustness under varying lighting and camera angles
- Add an in-app gesture guide and help panel
- Add optional user profiles
- Add more system and application integrations
- Add automated performance benchmarking
- Package the application for easier installation
- Add recorded demo GIFs and screenshots to this README

---

## 👨‍💻 Author

**Damindu Perera**

- GitHub: [Damindu-Perera](https://github.com/Damindu-Perera)
- Project Repository: [Human Finger Recognition / Gesture Control Studio](https://github.com/Damindu-Perera/human-finger-recognition)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

<div align="center">

**Built with Python, computer vision, and a little hand magic ✋✨**

</div>
