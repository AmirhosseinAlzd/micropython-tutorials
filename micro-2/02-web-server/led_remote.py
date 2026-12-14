# Control the LED from a phone: /on and /off
from machine import Pin
import socket
import wifi

led = Pin(2, Pin.OUT)
ip = wifi.connect().ifconfig()[0]

PAGE = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width">
<style>body{font-family:sans-serif;text-align:center}a{display:inline-block;margin:10px;padding:20px 40px;
background:#1d5fe0;color:#fff;border-radius:12px;text-decoration:none;font-size:24px}</style></head>
<body><h1>LED is %s</h1><a href="/on">ON</a><a href="/off">OFF</a></body></html>"""

server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 80))
server.listen(2)
print("Open http://%s/" % ip)

while True:
    client, _ = server.accept()
    try:
        request = client.recv(1024).decode()
        path = request.split(" ")[1] if " " in request else "/"
        if path == "/on":
            led.on()
        elif path == "/off":
            led.off()
        body = PAGE % ("ON" if led.value() else "OFF")
        client.send("HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n" + body)
    except OSError:
        pass
    finally:
        client.close()
