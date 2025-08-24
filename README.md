# GladoCam

A Python, OpenCV & ESP 8266 project for real-time face tracking with servo control.
Tracks faces using a webcam, moves servos via an ESP device, and visualizes tracking data with OpenCV. Includes logging, smoothing, deadzone handling, and scan mode.

![GladoCam](img/gladocam.png)

## Features

- Real-time face detection with Haar cascades
- Smooth face tracking to avoid jittery servo movements
- Deadzone support for stability
- Servo control via HTTP requests to an ESP device
- Automatic scan mode when no face is detected
- Continuation inertia for smooth transitions
- Full visual feedback: crosses, deadzone circle, lines, rectangles, and text info
- Logging only on mode change
- Based on easily 3D printable parts and cheap electronic components

### Installation

1. Clone the repository

```bash
git clone https://github.com/l-nmch/GladoCam.git
cd GladoCam
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

### Configuration

Configuration is handled via .env file using Pydantic Settings.

Example .env:

```bash
ESP_IP=http://192.168.1.20 # ESP32/8266 IP
DEADZONE=0.03 # Fraction around center where servos don’t move
SPEED_FACTOR=5 # Multiplier for servo movement speed
MAX_DERIV=20 # Max face movement per frame to avoid sudden jumps
CONTINUE_FACTOR=0.3 # Inertia factor when face temporarily disappears
NO_FACE_TIMEOUT=10 # Seconds without face before scan mode activates
CAM_INDEX=0 # Camera index for OpenCV
SCALE_FACTOR=1.2 # Image scale reduction per detection step
MIN_NEIGHBORS=5 # Min overlapping rectangles to validate a detection
MIN_FACE=80 # Minimum face size (pixels)
SMOOTH_ALPHA=0.2 # Exponential smoothing factor for face center
```

### Usage

Run the main script:

```bash
python main.py
```

Controls:

- ESC / Q -> Exit program

#### Parts 

- [3D Printed Arm](https://www.printables.com/model/414563-9g-servo-arm)
- [Servos](https://components101.com/motors/servo-motor-basics-pinout-datasheet)
- [ESP 8266 / Wifi Kit 8](https://heltec.org/project/wifi-kit-8/)

#### Pinout

- PIN 4: PAN Servo
- PIN 15 TILT Servo