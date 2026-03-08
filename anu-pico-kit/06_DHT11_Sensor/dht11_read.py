# DHT11 Temperature & Humidity — ANU Electronics Pi Beginners Kit
# Component 06 — Single-wire digital sensor
#
# Wiring:
#   DHT11 VCC (+) → 3V3
#   DHT11 DATA (S) → GP22
#   DHT11 GND (−)  → GND
#
# Library: Built-in 'dht' module in MicroPython — no install needed.
#
# ⚠️  Minimum 2 seconds between readings — the sensor hardware requires this.
#     Always use try/except to handle occasional read errors gracefully.

import dht
from machine import Pin
import utime

sensor = dht.DHT11(Pin(22))

print("DHT11 Sensor ready — reading every 2 seconds")
print("Temp (°C)\tTemp (°F)\tHumidity (%)")

while True:
    try:
        sensor.measure()                         # Trigger a reading
        temp_c = sensor.temperature()            # Celsius
        temp_f = round((temp_c * 9 / 5) + 32, 1) # Fahrenheit
        hum    = sensor.humidity()               # Percentage

        print(f"{temp_c}°C\t\t{temp_f}°F\t\t{hum}%")

        # Optional: alert if too hot
        if temp_c > 35:
            print("⚠️  WARNING: High temperature!")

    except OSError:
        print("Sensor read error — check wiring on GP22!")

    utime.sleep(2)    # DHT11 minimum interval: 2 seconds
