from machine import Pin, ADC
import time

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)   # full range 0..3.3 V

while True:
    raw = pot.read_u16()           # 0..65535
    volts = raw * 3.3 / 65535
    percent = raw * 100 // 65535
    print("raw:", raw, " volts: %.2f" % volts, " percent:", percent)
    time.sleep(0.2)
