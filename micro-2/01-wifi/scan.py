import network

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
AUTH = {0: "open", 1: "WEP", 2: "WPA-PSK", 3: "WPA2-PSK", 4: "WPA/WPA2", 5: "WPA2-ENT", 6: "WPA3"}

nets = sorted(wlan.scan(), key=lambda n: n[3], reverse=True)
for ssid, bssid, channel, rssi, auth, hidden in nets:
    name = ssid.decode() or "(hidden)"
    print("%-24s ch%-2d %4d dBm  %s" % (name, channel, rssi, AUTH.get(auth, auth)))
