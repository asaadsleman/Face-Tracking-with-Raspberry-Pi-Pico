import cv2
import serial
import time

# 🔧 CHANGE THIS TO MATCH YOUR SYSTEM
ser = serial.Serial("COM3", 115200)
time.sleep(2)

cap = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

FRAME_WIDTH = 640
SMOOTHING = 0.2
previous_angle = 90

def map_value(x, in_min, in_max, out_min, out_max):
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face_center_x = x + w // 2

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

        # Map face position to servo angle
        angle = map_value(face_center_x, 0, FRAME_WIDTH, 0, 180)

        # Clamp
        angle = max(0, min(180, angle))

        # Smooth motion
        angle = previous_angle + (angle - previous_angle) * SMOOTHING
        previous_angle = angle

        ser.write(f"{int(angle)}\n".encode())

        break

    cv2.imshow("Face Tracker", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
ser.close()
