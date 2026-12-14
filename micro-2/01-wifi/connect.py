import network
import time
import secrets

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

if not wlan.isconnected():
    print("Connecting to", secrets.WIFI_SSID)
    wlan.connect(secrets.WIFI_SSID, secrets.WIFI_PASSWORD)
    for _ in range(20):
        if wlan.isconnected():
            break
        time.sleep(0.5)

if wlan.isconnected():
    ip, mask, gw, dns = wlan.ifconfig()
    print("Connected. IP:", ip, " gateway:", gw)
else:
    print("Could not connect")
