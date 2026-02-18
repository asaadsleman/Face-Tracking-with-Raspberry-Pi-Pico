from machine import Pin, PWM
import sys
import select
import time

servo = PWM(Pin(15))
servo.freq(50)

# SG90 typical pulse width range:
# 0°  ≈ 0.5ms
# 180° ≈ 2.5ms
# 50Hz period = 20ms

def set_angle(angle):
    min_duty = 1638   # ~0.5ms
    max_duty = 8192   # ~2.5ms
    
    duty = int(min_duty + (angle / 180) * (max_duty - min_duty))
    servo.duty_u16(duty)

# Start centered
set_angle(90)

while True:
    if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
        data = sys.stdin.readline().strip()

        try:
            angle = int(data)
            angle = max(0, min(180, angle))
            set_angle(angle)
        except:
            pass
