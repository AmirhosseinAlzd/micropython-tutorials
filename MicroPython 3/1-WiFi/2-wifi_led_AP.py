import network
import socket
import machine

# Configure the GPIO pin (D1, GPIO5 for example)
led_pin = machine.Pin(4, machine.Pin.OUT)

# Set up Access Point
def setup_access_point():
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    ap.config(essid='ESP8266_AP', password='12345678')  # Configure SSID and password
    print("Access Point created with IP:", ap.ifconfig()[0])
    return ap.ifconfig()[0]

# HTML for the webpage
html = """<!DOCTYPE html>
<html>
<head>
    <title>ESP8266 Control</title>
</head>
<body>
    <h1>ESP8266 Web Control</h1>
    <button onclick="toggleLed('on')">Turn ON</button>
    <button onclick="toggleLed('off')">Turn OFF</button>
    <script>
        function toggleLed(state) {
            fetch('/' + state);
        }
    </script>
</body>
</html>
"""

# Create a simple web server
def start_server():
    addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
    s = socket.socket()
    s.bind(addr)
    s.listen(1)
    print('Listening on', addr)

    while True:
        cl, addr = s.accept()
        print('Client connected from', addr)
        request = cl.recv(1024).decode('utf-8')
        print('Request:', request)

        # Parse the request
        if '/on' in request:
            led_pin.on()
        elif '/off' in request:
            led_pin.off()

        # Send the response
        cl.send('HTTP/1.0 200 OK\r\nContent-type: text/html\r\n\r\n')
        cl.send(html)
        cl.close()

# Main execution
if __name__ == '__main__':
    ip_address = setup_access_point()
    print('ESP8266 Access Point started at:', ip_address)
    start_server()