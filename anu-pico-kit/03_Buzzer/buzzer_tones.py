# Buzzer & Musical Tones — ANU Electronics Pi Beginners Kit
# Component 03 — Play notes using PWM frequency control
#
# Wiring:
#   Buzzer VCC / + → 3V3
#   Buzzer GND / − → GND
#   Buzzer Signal  → GP16
#
# Use a PASSIVE buzzer for tone generation.
# Active buzzers only beep at one fixed frequency.

from machine import Pin, PWM
import utime

buzzer = PWM(Pin(16))

# ── Note frequencies in Hz ────────────────────────────────────────────────────
NOTES = {
    'C4': 262, 'D4': 294, 'E4': 330, 'F4': 349,
    'G4': 392, 'A4': 440, 'B4': 494,
    'C5': 523, 'D5': 587, 'E5': 659, 'G5': 784,
}

def play_note(note, duration):
    """Play a single note for a given duration in seconds."""
    buzzer.freq(NOTES[note])
    buzzer.duty_u16(32768)   # 50% duty = good tone volume
    utime.sleep(duration)
    buzzer.duty_u16(0)       # Silence between notes
    utime.sleep(0.05)

def silence():
    buzzer.duty_u16(0)

# ── Play a rising scale ───────────────────────────────────────────────────────
print("Playing rising scale...")
scale = [('C4', 0.3), ('D4', 0.3), ('E4', 0.3), ('F4', 0.3),
         ('G4', 0.3), ('A4', 0.3), ('B4', 0.3), ('C5', 0.6)]
for note, dur in scale:
    print(f"  Note: {note}")
    play_note(note, dur)

utime.sleep(1)

# ── Play a simple doorbell melody ────────────────────────────────────────────
print("Playing doorbell melody...")
doorbell = [('E5', 0.2), ('G5', 0.2), ('E5', 0.2), ('C5', 0.4)]
for note, dur in doorbell:
    play_note(note, dur)

utime.sleep(1)

# ── Alarm beep example ────────────────────────────────────────────────────────
print("Alarm beeps...")
for _ in range(5):
    buzzer.freq(2500)
    buzzer.duty_u16(32768)
    utime.sleep(0.1)
    buzzer.duty_u16(0)
    utime.sleep(0.1)

silence()
print("Done.")
