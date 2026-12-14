# Board A: sends a message to board B (put B's MAC below)
import network
import espnow
import time

sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.disconnect()

e = espnow.ESPNow()
e.active(True)
peer = b"\xff\xff\xff\xff\xff\xff"   # broadcast; use B's MAC for one-to-one
e.add_peer(peer)

n = 0
while True:
    e.send(peer, "hello %d" % n)
    n += 1
    time.sleep(1)
