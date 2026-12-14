# Reusable helper: import wifi; wifi.connect()
import network
import time
import secrets


def connect(timeout_s=10, led=None):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if wlan.isconnected():
        return wlan
    wlan.connect(secrets.WIFI_SSID, secrets.WIFI_PASSWORD)
    start = time.ticks_ms()
    while not wlan.isconnected():
        if led:
            led.value(not led.value())
        if time.ticks_diff(time.ticks_ms(), start) > timeout_s * 1000:
            raise OSError("Wi-Fi connection timed out")
        time.sleep_ms(250)
    if led:
        led.value(1)
    return wlan
