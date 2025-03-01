import network
import socket
import machine
import time
from time import sleep

# Replace with your network credentials
ssid = 'SSID'
password = 'PASS'


# Set up LED pin
led1 = machine.Pin(4, machine.Pin.OUT)
led2 = machine.Pin(5, machine.Pin.OUT)

# Function to connect to Wi-Fi
def connect_to_wifi():
    sta_if = network.WLAN(network.STA_IF)
    if not sta_if.isconnected():
        print('Connecting to network...')
        sta_if.active(True)
        sta_if.connect(ssid, password)
        while not sta_if.isconnected():
            pass
    print('Network connected!')
    print('IP Address:', sta_if.ifconfig()[0])
    return sta_if.ifconfig()[0]

# Function to handle HTTP requests
def web_page():
    # HTML content for the webpage
    html = """<html>
              <head> <title>ESP LED Control</title> </head>
              <body> <h2>ESP LED Control</h2>
              <p><a href="/?led1=on"><button>ON 1 </button></a></p>
              <p><a href="/?led1=off"><button>OFF 1</button></a></p>
              <p><a href="/?led2=on"><button>ON 2 </button></a></p>
              <p><a href="/?led2=off"><button>OFF 2</button></a></p>
              </body>
              </html>"""
    return html

# Connect to Wi-Fi
ip_address = connect_to_wifi()

# Set up a socket and listen for incoming connections
addr = socket.getaddrinfo(ip_address, 80)[0][-1]
s = socket.socket()
s.bind(addr)
s.listen(1)

print('Listening on', ip_address)

while True:
    # Accept client connections
    cl, addr = s.accept()
    print('Client connected from', addr)
    
    request = cl.recv(1024)
    request = str(request)
    print('Request:', request)
    
    
    # Parse the request to check if the LED needs to be turned ON or OFF

    led_on1 = request.find('/?led1=on')
    led_off1 = request.find('/?led1=off')
    led_on2 = request.find('/?led2=on')
    led_off2 = request.find('/?led2=off')
    
    if led_on1 != -1:
        print('LED1 on')
        led1.on()  # Turn ON the LED (GPIO0 on ESP8266 is inverted)
        
    if led_off1 != -1:
        print('LED1 off')
        led1.off()  # Turn OFF the LED
    if led_on2 != -1:
        print('LED2 on')
        led2.on()  # Turn ON the LED (GPIO0 on ESP8266 is inverted)
        
    if led_off2 != -1:
        print('LED2 off')
        led2.off()  # Turn OFF the LED
        
    # Send the HTML page to the client
    response = web_page()
    cl.send('HTTP/1.1 200 OK\r\n')
    cl.send(' ')
    cl.send('Connection: close\r\n\r\n')
    cl.sendall(response)
    
    cl.close()
