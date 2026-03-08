# LED Blink — ANU Electronics Pi Beginners Kit
# Component 01 — The "Hello World" of hardware
#
# Wiring:
#   LED Anode  (+, long leg) → 330Ω resistor → GP15
#   LED Cathode (-, short leg) → GND
#
# ⚠️  Pico W logic is 3.3V — always use a resistor with LEDs!
#     Max current per GPIO pin: 16mA

from machine import Pin
import utime

# Configure GP15 as a digital output
led = Pin(15, Pin.OUT)

print("LED Blink started — GP15")

while True:
    led.value(1)        # Turn ON  — GP15 = 3.3V
    print("LED ON")
    utime.sleep(0.5)    # Wait 0.5 seconds

    led.value(0)        # Turn OFF — GP15 = 0V
    print("LED OFF")
    utime.sleep(0.5)    # Wait 0.5 seconds
