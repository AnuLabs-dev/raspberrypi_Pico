# Push Button — ANU Electronics Pi Beginners Kit
# Component 04 — Digital input with debouncing
#
# Wiring:
#   Button one side → GP14  (uses internal PULL_UP — no resistor needed)
#   Button other side → GND
#   LED anode via 330Ω → GP15
#   LED cathode → GND
#
# PULL_UP: pin reads HIGH normally, LOW when button is pressed.

from machine import Pin
import utime

button    = Pin(14, Pin.IN, Pin.PULL_UP)
led       = Pin(15, Pin.OUT)
led_state = False
last_press = 0

print("Push Button ready — press to toggle LED on GP15")

while True:
    if button.value() == 0:          # Button is pressed (active LOW)
        now = utime.ticks_ms()
        # Debounce: ignore presses within 200ms of the last one
        if utime.ticks_diff(now, last_press) > 200:
            led_state = not led_state
            led.value(led_state)
            last_press = now
            print(f"Button pressed → LED {'ON' if led_state else 'OFF'}")
    utime.sleep_ms(10)
