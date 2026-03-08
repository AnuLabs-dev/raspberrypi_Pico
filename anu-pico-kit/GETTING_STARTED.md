# 🚀 Getting Started — ANU Electronics Pi Beginners Kit

Welcome! Follow this guide to go from unboxing to your first running script in under 10 minutes.

---

## Step 1 — Install Thonny IDE

1. Go to **[thonny.org](https://thonny.org)** and download the free installer for your OS
2. Install it and open Thonny

---

## Step 2 — Flash MicroPython Firmware

1. Hold the **BOOTSEL button** on your Pico W
2. While holding it, plug the USB cable into your computer
3. Release BOOTSEL — a drive called **RPI-RP2** appears on your PC
4. In Thonny: **Tools → Options → Interpreter**
5. Select **"MicroPython (Raspberry Pi Pico)"** from the dropdown
6. Click **"Install or update MicroPython"** → Thonny downloads and flashes automatically
7. The Shell panel shows `>>>` — you're ready! ✅

> **Tip:** If no drive appears, try a different USB cable — many phone cables are charge-only with no data lines.

---

## Step 3 — Run Your First Script

1. Open `01_LED_Blink/blink.py` from this repository in Thonny
2. Wire up: **LED anode → 330Ω resistor → GP15**, LED cathode → GND
3. Press **F5** to run
4. The LED blinks — 🎉 your kit is working!

---

## Step 4 — Install OLED Library (for lessons 11 & project)

1. Download this file: [ssd1306.py](https://raw.githubusercontent.com/micropython/micropython-lib/master/micropython/drivers/display/ssd1306/ssd1306.py)
2. Open it in Thonny
3. **File → Save As → Raspberry Pi Pico** → filename: `ssd1306.py`

Done — the OLED and Smart Home scripts will now work.

---

## Step 5 — Read the Full Tutorial

Open the HTML manual in your browser for full wiring diagrams, explanations and all project code:

```
docs/raspberry_pi_pico_tutorial.html
```

Just **double-click** the file — it opens in any browser with no internet needed.

---

## 🔧 Common Problems

| Problem | Solution |
|---------|---------|
| Pico not detected / no COM port | Try a different USB cable (must support data, not charge-only) |
| `>>>` not appearing in Thonny shell | Tools → Options → Interpreter → select correct port |
| "could not connect" error | Unplug, re-flash firmware by repeating Steps 2–3 |
| PIR triggering constantly | Wait 30 seconds after power-on for calibration |
| DHT11 always returns error | Check wiring on GP22; always use `try/except` |
| OLED shows nothing | Run `from machine import I2C, Pin; I2C(0,sda=Pin(0),scl=Pin(1)).scan()` in Shell to confirm I2C address |
| `ModuleNotFoundError: ssd1306` | Install ssd1306.py to Pico flash — see Step 4 above |
| Linux: permission denied on USB | Run `sudo usermod -a -G dialout $USER` then log out and back in |

---

## 📞 Support

**ANU Electronics** · [anuelectronics.com](https://anuelectronics.com)
📍 4/257 Bajanai Koil Street, Sholavaram, Chennai 600067
📞 +91 93454 49314

---

*Happy Making! 🛠️*
