# IR Obstacle Sensor — ANU Electronics Pi Beginners Kit
# Component 09 — Detect nearby objects (active LOW output)
#
# Wiring:
#   IR Module VCC → 3V3
#   IR Module GND → GND
#   IR Module OUT → GP20
#   LED anode via 330Ω → GP15
#   LED cathode → GND
#
# OUT = LOW (0) when object detected
# OUT = HIGH (1) when clear
#
# Detection range adjustable via onboard blue trimmer pot:
#   Turn clockwise → increase range (typically 2–30cm)

from machine import Pin
import utime

ir  = Pin(20, Pin.IN)
led = Pin(15, Pin.OUT)

count     = 0
prev_state = 1    # Start as clear (HIGH)

print("IR Obstacle Sensor ready — GP20")
print("Place object in front of sensor to detect")

while True:
    current = ir.value()

    if current == 0:     # Object detected (active LOW)
        led.value(1)
        if prev_state == 1:    # New detection (HIGH → LOW edge)
            count += 1
            print(f"🚨 Object detected! Count: {count}")
    else:
        led.value(0)
        if prev_state == 0:
            print("✅  Object removed — clear")

    prev_state = current
    utime.sleep_ms(100)
