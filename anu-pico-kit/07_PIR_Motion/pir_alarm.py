# PIR Motion Sensor — ANU Electronics Pi Beginners Kit
# Component 07 — Passive Infrared motion detection
#
# Wiring:
#   PIR VCC  → 3V3 (or VSYS for 5V models)
#   PIR OUT  → GP28
#   PIR GND  → GND
#   LED anode via 330Ω → GP15
#   LED cathode → GND
#
# ⚠️  IMPORTANT: Always wait 30 seconds after power-on for PIR calibration.
#     Skipping this causes constant false triggers. This is normal behaviour
#     for all PIR sensors — they need to settle to ambient infrared levels.

from machine import Pin
import utime

pir = Pin(28, Pin.IN)
led = Pin(15, Pin.OUT)

print("PIR warming up — please wait 30 seconds...")
utime.sleep(30)    # Critical: PIR calibration time
print("Ready — monitoring for motion on GP28")

while True:
    if pir.value() == 1:    # Motion detected — output goes HIGH
        print("⚠️  Motion Detected!")
        led.value(1)
        utime.sleep(2)      # Keep LED on for 2 seconds
        led.value(0)
    utime.sleep_ms(100)
