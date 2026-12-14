# Hunter board: the closer to the treasure board (running sender.py), the faster it beeps
import network
import espnow
from machine import Pin, PWM
import time

sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.disconnect()
e = espnow.ESPNow()
e.active(True)
buzzer = PWM(Pin(23), freq=2000, duty_u16=0)
rssi = -100

while True:
    host, msg = e.recv(50)
    if host:
        rssi = e.peers_table.get(host, (rssi,))[0]
    gap = max(50, min(1000, (-rssi - 30) * 20))
    buzzer.duty_u16(20000)
    time.sleep_ms(40)
    buzzer.duty_u16(0)
    time.sleep_ms(gap)
