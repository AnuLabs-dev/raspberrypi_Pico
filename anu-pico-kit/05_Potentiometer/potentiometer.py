# Potentiometer — ANU Electronics Pi Beginners Kit
# Component 05 — Analog input with ADC → LED brightness control
#
# Wiring:
#   Pot left leg   → GND
#   Pot middle leg (wiper) → GP26 (ADC0)
#   Pot right leg  → 3V3
#   LED anode via 330Ω → GP15 (PWM)
#   LED cathode → GND
#
# ADC returns 0–65535 (12-bit value scaled to 16-bit)
# Turning the knob changes voltage 0V–3.3V on the wiper pin

from machine import ADC, Pin, PWM
import utime

pot = ADC(Pin(26))     # Potentiometer on ADC0
led = PWM(Pin(15))     # LED with PWM brightness control
led.freq(1000)

print("Potentiometer → LED brightness control")
print("Turn the knob and watch the LED dim/brighten")
print("ADC Raw\t\t%\t\tLED Brightness")

while True:
    value   = pot.read_u16()              # 0 to 65535
    led.duty_u16(value)                   # Direct brightness mapping
    percent = int(value / 655.35)
    print(f"{value}\t\t{percent}%\t\t{percent}%")
    utime.sleep_ms(100)
