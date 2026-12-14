from machine import Pin, PWM
import time

buzzer = PWM(Pin(23), freq=440, duty_u16=0)
FREQ = {"C": 262, "D": 294, "E": 330, "F": 349, "G": 392, "A": 440, "-": 0}
SONG = "CCGGAAG-FFEEDDC-"

for note in SONG:
    f = FREQ[note]
    if f:
        buzzer.freq(f)
        buzzer.duty_u16(32768)
    time.sleep_ms(350)
    buzzer.duty_u16(0)
    time.sleep_ms(50)
