# OLED Display (SSD1306 128×64) — ANU Electronics Pi Beginners Kit
# Component 11 — I2C display showing live DHT11 sensor data
#
# Wiring:
#   OLED VCC → 3V3
#   OLED GND → GND
#   OLED SCL → GP1  (I2C0 SCL)
#   OLED SDA → GP0  (I2C0 SDA)
#   DHT11 DATA → GP22
#
# ── LIBRARY SETUP (one-time) ──────────────────────────────────────────────────
# 1. Download ssd1306.py from:
#    https://raw.githubusercontent.com/micropython/micropython-lib/master/micropython/drivers/display/ssd1306/ssd1306.py
# 2. In Thonny: File → Open → paste URL or open the downloaded file
# 3. File → Save As → Raspberry Pi Pico → save as "ssd1306.py"
# ─────────────────────────────────────────────────────────────────────────────

from machine import Pin, I2C
import ssd1306, dht, utime

# Initialise I2C bus and OLED
i2c  = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
dht_sensor = dht.DHT11(Pin(22))

def show_splash():
    oled.fill(0)
    oled.rect(0, 0, 128, 64, 1)          # Border
    oled.text("ANU Electronics", 8, 10)
    oled.text("Pi Beginners Kit", 4, 28)
    oled.text("OLED Ready!", 20, 46)
    oled.show()
    utime.sleep(2)

show_splash()
print("OLED live DHT11 dashboard started")

while True:
    try:
        dht_sensor.measure()
        t = dht_sensor.temperature()
        h = dht_sensor.humidity()

        oled.fill(0)                           # Clear screen
        oled.text("Anu Electronics", 0, 0)    # Header
        oled.hline(0, 10, 128, 1)              # Divider line
        oled.text(f"Temp:  {t} C", 0, 18)
        oled.text(f"Humid: {h} %", 0, 34)

        # Comfort indicator
        comfort = "Comfortable" if 18 <= t <= 27 else ("Hot!" if t > 27 else "Cold")
        oled.text(comfort, 0, 50)
        oled.show()

        print(f"Temp: {t}°C | Humidity: {h}%")

    except OSError:
        oled.fill(0)
        oled.text("Sensor Error!", 10, 25)
        oled.show()
        print("DHT11 read error")

    utime.sleep(2)
