import socket
import wifi

ip = wifi.connect().ifconfig()[0]
server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 80))
server.listen(2)
print("Open http://%s/" % ip)

while True:
    client, addr = server.accept()
    client.recv(1024)
    client.send(b"HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n")
    client.send(b"<h1>Hello from ESP32</h1>")
    client.close()
