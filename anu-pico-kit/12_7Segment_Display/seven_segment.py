# 7-Segment Display — ANU Electronics Pi Beginners Kit
# Component 12 — Count 0–9 using GPIO-driven segments
#
# Wiring (Common Cathode, single digit):
#   Each segment via 220Ω resistor:
#     Segment a → GP2    Segment e → GP6
#     Segment b → GP3    Segment f → GP7
#     Segment c → GP4    Segment g → GP8
#     Segment d → GP5
#   COM (common cathode) → GND
#
#   7-Segment layout:
#        aaa
#       f   b
#       f   b
#        ggg
#       e   c
#       e   c
#        ddd
#
# ⚠️  Common Anode displays: connect COM to 3V3 and invert all values (1→0, 0→1)

from machine import Pin
import utime

# Segments a, b, c, d, e, f, g mapped to GP2–GP8
segs = [Pin(i, Pin.OUT) for i in range(2, 9)]

# Digit patterns: [a, b, c, d, e, f, g] — 1=ON, 0=OFF
DIGITS = {
    0: [1, 1, 1, 1, 1, 1, 0],
    1: [0, 1, 1, 0, 0, 0, 0],
    2: [1, 1, 0, 1, 1, 0, 1],
    3: [1, 1, 1, 1, 0, 0, 1],
    4: [0, 1, 1, 0, 0, 1, 1],
    5: [1, 0, 1, 1, 0, 1, 1],
    6: [1, 0, 1, 1, 1, 1, 1],
    7: [1, 1, 1, 0, 0, 0, 0],
    8: [1, 1, 1, 1, 1, 1, 1],
    9: [1, 1, 1, 1, 0, 1, 1],
}

def show_digit(n):
    """Display digit 0–9 on the 7-segment display."""
    for seg, val in zip(segs, DIGITS[n]):
        seg.value(val)

def clear_display():
    for seg in segs:
        seg.value(0)

print("7-Segment Display counting 0–9 (GP2–GP8)")

while True:
    for i in range(10):
        show_digit(i)
        print(f"Displaying: {i}")
        utime.sleep(0.8)
    clear_display()
    utime.sleep(0.3)
