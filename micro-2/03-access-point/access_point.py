# The board makes its own Wi-Fi network: no router needed
import network

ap = network.WLAN(network.AP_IF)
ap.active(True)
ap.config(essid="ESP32-Class", password="choose-a-password", authmode=3)  # WPA2, 8+ chars

print("Network: ESP32-Class")
print("Board IP:", ap.ifconfig()[0])   # usually 192.168.4.1
