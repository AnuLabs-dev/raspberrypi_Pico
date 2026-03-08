# 🍓 ANU Electronics — Raspberry Pi Pico W Beginners Kit

> **Complete MicroPython learning kit for students, makers & engineers.**
> From your first LED blink to a fully working Smart Home Dashboard — everything included.

[![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%20Pico%20W-c51a4a?style=flat&logo=raspberrypi)](https://raspberrypi.com/products/raspberry-pi-pico/)
[![Language](https://img.shields.io/badge/Language-MicroPython-3776AB?style=flat&logo=python)](https://micropython.org)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Components](https://img.shields.io/badge/Components-12-green.svg)](#-components)
[![Project](https://img.shields.io/badge/Project-Smart%20Home%20Dashboard-orange.svg)](#-capstone-project)

---

## 📦 What's in This Repository

| Folder | Contents |
|--------|----------|
| `01_LED_Blink` … `12_7Segment_Display` | MicroPython scripts for all 12 kit components |
| `project_Smart_Home_Dashboard/` | Complete 8-component capstone project |
| `docs/` | Full interactive HTML tutorial manual |

---

## 🚀 Quick Start

### 1. Set Up Thonny IDE
1. Download **Thonny** (free) from [thonny.org](https://thonny.org)
2. Hold **BOOTSEL** on your Pico W, plug in USB → release BOOTSEL
3. In Thonny: **Tools → Options → Interpreter** → select **"MicroPython (Raspberry Pi Pico)"**
4. Click **"Install or update MicroPython"** — Thonny handles everything automatically
5. The Shell panel shows `>>>` when ready ✅

### 2. Install OLED Library (one-time, for OLED & Smart Home project)
1. Download `ssd1306.py` from the [MicroPython GitHub](https://raw.githubusercontent.com/micropython/micropython-lib/master/micropython/drivers/display/ssd1306/ssd1306.py)
2. In Thonny: **File → Open** that file → **File → Save As → Raspberry Pi Pico** → save as `ssd1306.py`

### 3. Run Your First Script
1. Open `01_LED_Blink/blink.py` in Thonny
2. Press **F5** (Run)
3. LED on GP15 blinks every 0.5 seconds 🎉

---

## 💡 Components

| # | Component | Script | Key Pins |
|---|-----------|--------|----------|
| 01 | LED Blink | `blink.py` | GP15 |
| 02 | RGB LED & PWM | `rgb_led.py` | GP13 (R), GP14 (G), GP15 (B) |
| 03 | Buzzer & Musical Tones | `buzzer_tones.py` | GP16 |
| 04 | Push Button | `button_toggle.py` | GP14, GP15 |
| 05 | Potentiometer | `potentiometer.py` | GP26 (ADC0), GP15 |
| 06 | DHT11 Temp & Humidity | `dht11_read.py` | GP22 |
| 07 | PIR Motion Sensor | `pir_alarm.py` | GP28, GP15 |
| 08 | LDR Light Sensor | `ldr_autobright.py` | GP26 (ADC0), GP15 |
| 09 | IR Obstacle Sensor | `ir_sensor.py` | GP20, GP15 |
| 10 | Flame Sensor | `fire_alarm.py` | GP21, GP16, GP15 |
| 11 | OLED Display (SSD1306) | `oled_dashboard.py` | GP0 (SDA), GP1 (SCL) |
| 12 | 7-Segment Display | `seven_segment.py` | GP2–GP8 |

---

## 🏠 Capstone Project

### Smart Home Dashboard
Combines **8 components** into a complete live monitoring system.

| Sensor/Actuator | Pin | Function |
|----------------|-----|---------|
| DHT11 | GP22 | Temperature & humidity |
| PIR | GP28 | Motion detection |
| LDR | GP26 (ADC) | Ambient light level |
| Flame Sensor | GP21 | Fire detection |
| OLED Display | GP0/GP1 (I2C) | Live data dashboard |
| RGB LED | GP13/14/15 | Status indicator |
| Buzzer | GP16 | Alarm |
| Button | GP17 | Mute/unmute alarm |

**RGB status codes:** 🔴 Red = Flame detected · 🟠 Orange = Temp > 30°C · 🟢 Green = All safe

---

## 📌 Pico W Pin Reference

```
            ┌──────────────────────────┐
     GP0 ←→ │ I2C0 SDA   VSYS         │ ← 5V in (USB)
     GP1 ←→ │ I2C0 SCL   GND          │
        GND │            3V3_EN        │
     GP2 →  │ 7-seg a    3V3 OUT       │ → 3.3V power
     GP3 →  │ 7-seg b    ADC_REF       │
     GP4 →  │ 7-seg c    GP28 (ADC2)   │ ← PIR / analog
     GP5 →  │ 7-seg d    GND           │
        GND │            GP27 (ADC1)   │ ← analog
     GP6 →  │ 7-seg e    GP26 (ADC0)   │ ← Pot / LDR
     GP7 →  │ 7-seg f    RUN           │
     GP8 →  │ 7-seg g    GP22          │ ← DHT11
     GP9    │            GND           │
        GND │            GP21          │ ← Flame
    GP10    │            GP20          │ ← IR sensor
    GP11    │            GP19          │
    GP12    │            GP18          │
    GP13 ~  │ RGB Red    GND           │
    GP14 ~  │ RGB Green  GP17          │ ← Button (mute)
    GP15 ~  │ RGB Blue   GP16 ~        │ ← Buzzer
            └──────────────────────────┘
  ~ = PWM capable   ←→ = I2C
```

**Key specs:** 3.3V logic · 133MHz dual-core · 26 GPIO · 3× ADC · WiFi (CYW43439) · 40 pins

---

## 📖 Documentation

```
docs/raspberry_pi_pico_tutorial.html
```

Open in any web browser — no internet required. Covers all 12 components, the Smart Home project, MicroPython basics, Thonny setup, and a resistor colour code reference.

---

## ⚠️ Safety & Tips

- **3.3V logic** — never connect 5V signals directly to GPIO. Max 16mA per pin
- Always use a **330Ω resistor** in series with any LED
- Wait **30 seconds** after powering on before testing the **PIR sensor**
- DHT11 needs a **minimum 2 seconds** between readings — always use `try/except`
- **OLED**: if nothing shows, run `I2C(0,...).scan()` in the Thonny shell to confirm address
- Save your main script as `main.py` on the Pico to auto-run on every power-up
- Press the **red Stop button** in Thonny before unplugging USB

---

## 🛒 Get the Kit

Sold by **ANU Electronics** · [anuelectronics.com](https://anuelectronics.com)
📍 4/257 Bajanai Koil Street, Sholavaram, Chennai 600067 · 📞 +91 93454 49314

Each kit includes the Raspberry Pi Pico W, all components, breadboard, jumper wires, USB cable, and a printed quick-start card.

---

## 📄 License

This repository is licensed under the [MIT License](LICENSE). Free to use, modify, and distribute for personal and educational purposes.

---

*ANU Electronics · Pi Beginners Kit · Made for learners, by makers.*
