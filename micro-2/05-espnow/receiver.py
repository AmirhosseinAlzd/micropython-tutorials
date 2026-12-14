# Board B: prints messages and signal strength (RSSI)
import network
import espnow
import ubinascii

sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.disconnect()
print("My MAC:", ubinascii.hexlify(sta.config("mac"), ":").decode())

e = espnow.ESPNow()
e.active(True)

while True:
    host, msg = e.recv()
    if msg:
        rssi = e.peers_table.get(host, (None,))[0]
        print(msg.decode(), "| RSSI:", rssi, "dBm")
