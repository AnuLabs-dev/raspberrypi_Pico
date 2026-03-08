# Smart Home Dashboard — ANU Electronics Pi Beginners Kit
# Capstone Project — Combines 8 components into one complete system
#
# Components Used:
#   DHT11 Sensor  → GP22
#   PIR Motion    → GP28
#   LDR Sensor    → GP26 (ADC0)
#   Flame Sensor  → GP21
#   OLED Display  → GP0 (SDA), GP1 (SCL) via I2C0
#   RGB LED       → GP13 (R), GP14 (G), GP15 (B)
#   Buzzer        → GP16
#   Push Button   → GP17 (mute/unmute alarm)
#
# RGB LED status codes:
#   🔴 RED    — Flame detected!
#   🟠 ORANGE — Temperature > 30°C (hot warning)
#   🟢 GREEN  — All sensors safe
#
# ── LIBRARY SETUP ─────────────────────────────────────────────────────────────
# Install ssd1306.py to Pico flash before running.
# See 11_OLED_Display/install_ssd1306.py for instructions.
# ─────────────────────────────────────────────────────────────────────────────

from machine import Pin, I2C, ADC, PWM
import dht, ssd1306, utime

# ── Initialise all components ─────────────────────────────────────────────────
dht_s  = dht.DHT11(Pin(22))
pir    = Pin(28, Pin.IN)
ldr    = ADC(Pin(26))
flame  = Pin(21, Pin.IN)
buzzer = PWM(Pin(16)); buzzer.freq(2500)
mute_btn = Pin(17, Pin.IN, Pin.PULL_UP)

r = PWM(Pin(13)); g = PWM(Pin(14)); b = PWM(Pin(15))
for p in [r, g, b]:
    p.freq(1000)

i2c  = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# ── Helper functions ──────────────────────────────────────────────────────────
def set_rgb(rv, gv, bv):
    """Set RGB LED colour (0–255 per channel)."""
    r.duty_u16(rv * 257)
    g.duty_u16(gv * 257)
    b.duty_u16(bv * 257)

def rgb_off():
    set_rgb(0, 0, 0)

def buzzer_off():
    buzzer.duty_u16(0)

# ── Startup splash ────────────────────────────────────────────────────────────
oled.fill(0)
oled.rect(0, 0, 128, 64, 1)
oled.text("ANU Electronics", 7, 10)
oled.text("Smart Home Kit", 10, 28)
oled.text("Starting...", 24, 46)
oled.show()
set_rgb(0, 50, 100)    # Blue glow on startup
utime.sleep(2)

print("Smart Home Dashboard started")
print("PIR: warming up (30s)...")
utime.sleep(30)
print("PIR ready — all systems monitoring")

# ── State variables ────────────────────────────────────────────────────────────
temp      = 0
hum       = 0
last_read = 0
muted     = False
last_mute = 0

# ── Main loop ─────────────────────────────────────────────────────────────────
while True:
    now = utime.ticks_ms()

    # Mute button toggle (debounced)
    if mute_btn.value() == 0:
        if utime.ticks_diff(now, last_mute) > 300:
            muted = not muted
            last_mute = now
            print(f"Alarm {'MUTED' if muted else 'UNMUTED'}")

    # Read DHT11 every 3 seconds
    if utime.ticks_diff(now, last_read) > 3000:
        try:
            dht_s.measure()
            temp = dht_s.temperature()
            hum  = dht_s.humidity()
            last_read = now
        except:
            pass

    # Read other sensors
    light  = int(ldr.read_u16() / 655.35)    # 0–100%
    motion = pir.value()                       # 1 = motion
    fire   = (flame.value() == 0)             # True = flame detected

    # ── RGB status indicator ──────────────────────────────────────────────────
    if fire:
        set_rgb(255, 0, 0)                    # RED — fire!
        if not muted:
            buzzer.duty_u16(32768)
    elif temp > 30:
        set_rgb(255, 80, 0)                   # ORANGE — hot
        buzzer_off()
    else:
        set_rgb(0, 200, 0)                    # GREEN — safe
        buzzer_off()

    # ── OLED update ───────────────────────────────────────────────────────────
    oled.fill(0)
    oled.text("SMART HOME", 24, 0)
    oled.hline(0, 10, 128, 1)
    oled.text(f"T:{temp}C  H:{hum}%",         0, 15)
    oled.text(f"Light: {light}%",              0, 28)
    oled.text(f"Motion: {'YES' if motion else 'No '}",  0, 41)
    oled.text(f"Fire:   {'YES!' if fire else 'Safe'}",  0, 54)
    oled.show()

    # ── Serial output ─────────────────────────────────────────────────────────
    status = "FIRE!" if fire else ("HOT" if temp > 30 else "OK")
    print(f"T:{temp}°C H:{hum}% Light:{light}% Motion:{'Y' if motion else 'N'} Fire:{'Y' if fire else 'N'} [{status}]")

    utime.sleep_ms(500)
