# LDR Light Sensor — ANU Electronics Pi Beginners Kit
# Component 08 — Analog light intensity → auto brightness LED
#
# Wiring:
#   LDR Module VCC → 3V3
#   LDR Module GND → GND
#   LDR Module AO  → GP26 (ADC0)
#   LED anode via 330Ω → GP15 (PWM)
#   LED cathode → GND
#
# Brighter light → higher ADC reading → LED dims (night-light mode)
# Darker room   → lower ADC reading  → LED brightens automatically

from machine import ADC, Pin, PWM
import utime

ldr = ADC(Pin(26))     # LDR analog input on ADC0
led = PWM(Pin(15))     # LED with PWM output
led.freq(1000)

print("LDR Light Sensor — auto brightness control")
print("Cover sensor to brighten LED | Shine light to dim it")
print("Light%\t\tLED Brightness%")

while True:
    raw       = ldr.read_u16()          # 0–65535 (bright=high)
    inverted  = 65535 - raw             # Invert: dark room → bright LED
    led.duty_u16(inverted)

    light_pct = int(raw / 655.35)
    led_pct   = 100 - light_pct

    level = "BRIGHT" if light_pct > 70 else ("DIM" if light_pct > 30 else "DARK")
    print(f"{light_pct}% ({level})\t\tLED: {led_pct}%")

    utime.sleep_ms(300)
