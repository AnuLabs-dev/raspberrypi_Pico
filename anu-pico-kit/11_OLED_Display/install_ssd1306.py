# ssd1306_install.py — Helper to download ssd1306 driver to Pico
# ANU Electronics Pi Beginners Kit
#
# Run this script ONCE on your Pico W (requires WiFi connection).
# It downloads the SSD1306 MicroPython driver and saves it to the Pico's flash.
#
# If you don't have WiFi set up yet, manually download ssd1306.py from:
# https://raw.githubusercontent.com/micropython/micropython-lib/master/micropython/drivers/display/ssd1306/ssd1306.py
# Then in Thonny: File → Save As → Raspberry Pi Pico → save as "ssd1306.py"

import network, urequests, utime

WIFI_SSID = "YOUR_WIFI_SSID"
WIFI_PASS = "YOUR_WIFI_PASSWORD"

SSD1306_URL = (
    "https://raw.githubusercontent.com/micropython/micropython-lib"
    "/master/micropython/drivers/display/ssd1306/ssd1306.py"
)

# Connect to WiFi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PASS)
print("Connecting to WiFi...")
for _ in range(20):
    if wlan.isconnected():
        break
    utime.sleep(1)

if not wlan.isconnected():
    print("WiFi failed — download ssd1306.py manually (see comment above)")
else:
    print(f"Connected: {wlan.ifconfig()[0]}")
    print("Downloading ssd1306.py...")
    r = urequests.get(SSD1306_URL)
    with open("ssd1306.py", "w") as f:
        f.write(r.text)
    r.close()
    print("ssd1306.py saved to Pico flash. You can now run oled_dashboard.py!")
