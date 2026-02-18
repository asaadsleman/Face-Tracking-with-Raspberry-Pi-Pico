import cv2
import serial
import time

# TODO: Change to your correct port
ser = serial.Serial("COM3", 115200)
time.sleep(2)

cap = cv2.VideoCapture(0)

# Load Haar cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

FRAME_WIDTH = 640

def map_value(x, in_min, in_max, out_min, out_max):
    # TODO: Implement linear mapping function
    return 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face_center_x = x + w // 2

        # Draw rectangle
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

        # TODO:
        # 1. Map face_center_x (0–640)
        #    to servo angle (0–180)
        # 2. Convert to integer
        # 3. Send over serial

        break  # Only track first face

    cv2.imshow("Face Tracker", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
