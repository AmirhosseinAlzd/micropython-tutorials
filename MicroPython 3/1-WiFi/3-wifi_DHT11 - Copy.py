import network
import socket
from machine import Pin
import dht
from time import sleep

# Wi-Fi details
SSID = 'SSID'
PASSWORD = 'PASS'

# Set up the DHT11 sensor
sensor = dht.DHT11(Pin(5))

# Connect to Wi-Fi
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print('Connecting to WiFi...')
        wlan.connect(SSID, PASSWORD)
        while not wlan.isconnected():
            sleep(1)
    print('Connected to WiFi')
    print('IP address:', wlan.ifconfig()[0])

# Initialize Wi-Fi connection
connect_wifi()

# Create a simple web page with sensor data
def web_page():
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>ESP32 DHT11 Sensor</title>
        </head>
        <body>
            <h1>ESP32 DHT11 Sensor Data</h1>
            <p>Temperature: <strong>{0} °C</strong></p>
            <p>Humidity: <strong>{1} %</strong></p>
        </body>
        </html>
        """.format(temp, hum)
        return html
    except OSError as e:
        return """
        <html>
        <body>
            <h1>Error</h1>
            <p>Failed to read sensor.</p>
        </body>
        </html>
        """

# Set up the socket server
def start_server():
    addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
    s = socket.socket()
    s.bind(addr)
    s.listen(1)
    print('Listening on', addr)

    while True:
        cl, addr = s.accept()
        print('Client connected from', addr)
        request = cl.recv(1024)
        print('Request:', request)
        
        # Serve the web page with sensor data
        response = web_page()
        cl.send('HTTP/1.1 200 OK\r\n')
        cl.send('Content-Type: text/html\r\n')
        cl.send('Connection: close\r\n')
        cl.send('\r\n')
        cl.send(response)
        cl.close()

# Start the web server
start_server()
