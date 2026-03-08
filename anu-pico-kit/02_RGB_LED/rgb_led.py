# RGB LED & PWM — ANU Electronics Pi Beginners Kit
# Component 02 — Mix any colour using PWM duty cycle
#
# Wiring (Common Cathode RGB LED):
#   Red leg   → 220Ω → GP13
#   GND leg   (longest) → GND
#   Green leg → 220Ω → GP14
#   Blue leg  → 220Ω → GP15
#
# PWM duty_u16() accepts 0–65535
# We use 0–255 range and multiply by 257 to scale

from machine import Pin, PWM
import utime

red   = PWM(Pin(13))
green = PWM(Pin(14))
blue  = PWM(Pin(15))

for p in [red, green, blue]:
    p.freq(1000)    # 1kHz PWM frequency

def set_rgb(r, g, b):
    """Set RGB colour. r, g, b: values 0–255."""
    red.duty_u16(r * 257)
    green.duty_u16(g * 257)
    blue.duty_u16(b * 257)

def fade_to(r1, g1, b1, r2, g2, b2, steps=50, delay=0.02):
    """Smoothly fade from one colour to another."""
    for i in range(steps + 1):
        t = i / steps
        set_rgb(
            int(r1 + (r2 - r1) * t),
            int(g1 + (g2 - g1) * t),
            int(b1 + (b2 - b1) * t)
        )
        utime.sleep(delay)

print("RGB LED colour cycle — GP13/14/15")

while True:
    colours = [
        (255, 0,   0,   "Red"),
        (0,   255, 0,   "Green"),
        (0,   0,   255, "Blue"),
        (255, 255, 0,   "Yellow"),
        (0,   255, 255, "Cyan"),
        (255, 0,   255, "Magenta"),
        (255, 255, 255, "White"),
        (255, 80,  0,   "Orange"),
    ]
    for r, g, b, name in colours:
        print(f"Colour: {name}")
        set_rgb(r, g, b)
        utime.sleep(1)
