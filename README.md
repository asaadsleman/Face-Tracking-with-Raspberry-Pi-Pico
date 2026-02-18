# One-Axis Face Tracking Camera (Raspberry Pi Pico)

## Goal
Track a face horizontally using:
- Laptop webcam
- OpenCV
- Serial communication
- SG90 Servo
- Raspberry Pi Pico

---

## Setup

### 1. Install Python packages
pip install -r requirements.txt

### 2. Flash Pico
Upload pico/main.py using Thonny (MicroPython).

### 3. Run Laptop Code
Edit COM port inside:
laptop/face_tracking.py

Then run:
python face_tracking.py

---

## Your Tasks
Complete the TODO sections in:

- laptop/face_tracking.py
- pico/main.py

---

## Challenge
Make the servo move smoothly without shaking.
