# Connect to the board's network, open 192.168.4.1 and pick a color
from machine import Pin
import network
import neopixel
import socket

ring = neopixel.NeoPixel(Pin(4), 12)
ap = network.WLAN(network.AP_IF)
ap.active(True)
ap.config(essid="ESP32-Color", password="choose-a-password", authmode=3)

PAGE = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width"></head>
<body style="font-family:sans-serif;text-align:center"><h2>Pick a color</h2>
<form action="/set"><input type="color" name="c" value="#1d5fe0" style="width:150px;height:150px">
<br><button style="font-size:22px;margin-top:12px">Send</button></form></body></html>"""

def parse_color(path):
    if "c=%23" not in path:
        return None
    h = path.split("c=%23")[1][:6]
    return tuple(int(h[i:i + 2], 16) // 4 for i in (0, 2, 4))

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 80))
server.listen(2)

while True:
    client, _ = server.accept()
    try:
        line = client.recv(1024).decode().split("\r\n")[0]
        color = parse_color(line)
        if color:
            ring.fill(color)
            ring.write()
        client.send("HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n" + PAGE)
    except (OSError, ValueError):
        pass
    finally:
        client.close()
