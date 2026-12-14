import network
import machine
import ubinascii
import wifi

wlan = wifi.connect()
mac = ubinascii.hexlify(wlan.config("mac"), ":").decode()
print("MAC:      ", mac)
print("IP:       ", wlan.ifconfig()[0])
print("RSSI:     ", wlan.status("rssi"), "dBm")
print("CPU freq: ", machine.freq() // 1000000, "MHz")
print("Unique ID:", ubinascii.hexlify(machine.unique_id()).decode())
