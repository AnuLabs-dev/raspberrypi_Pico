# Flame Sensor — ANU Electronics Pi Beginners Kit
# Component 10 — Fire detection alarm with buzzer + LED
#
# Wiring:
#   Flame Sensor VCC → 3V3
#   Flame Sensor DO  → GP21
#   Flame Sensor GND → GND
#   Buzzer Signal    → GP16
#   Red LED via 330Ω → GP15
#
# DO = LOW (0) when flame detected (active LOW)
# DO = HIGH (1) when no flame
#
# ⚠️  TEST SAFELY: Hold a lighter ~20cm from the sensor face.
#     Never point flame at breadboard or wiring.
#     For demonstration only — not for safety-critical use.

from machine import Pin, PWM
import utime

flame  = Pin(21, Pin.IN)
buzzer = PWM(Pin(16))
buzzer.freq(2500)
led    = Pin(15, Pin.OUT)

def alarm_on():
    led.value(1)
    buzzer.duty_u16(32768)    # 50% duty — loud alarm tone

def alarm_off():
    led.value(0)
    buzzer.duty_u16(0)

print("🔥 Fire alarm system active — monitoring GP21")
print("⚠️  Demo use only. Not for safety-critical applications.")

while True:
    if flame.value() == 0:    # 0 = flame detected!
        print("🔥 FLAME DETECTED — EVACUATE!")
        alarm_on()
    else:
        if led.value():       # Only print when transitioning from alarm
            print("✅  No flame — system safe")
        alarm_off()
    utime.sleep_ms(200)
