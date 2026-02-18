from machine import Pin, PWM
import sys
import time

servo = PWM(Pin(15))
servo.freq(50)

def set_angle(angle):
    # TODO:
    # Convert 0–180 angle
    # to correct PWM duty cycle
    pass

while True:
    if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
        data = sys.stdin.readline().strip()

        # TODO:
        # 1. Convert data to integer
        # 2. Clamp between 0–180
        # 3. Call set_angle(angle)
