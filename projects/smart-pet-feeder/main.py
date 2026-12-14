from machine import Pin
from network import WLAN, AP_IF
from time import sleep, localtime
from usocket import socket, SOCK_STREAM, AF_INET
import time

# Wi-Fi Configuration for Access Point (AP) mode
ssid = 'SmartCatBowl'
password = 'choose-a-password'   # 8+ characters

# Static IP configuration
ap_ip = '192.168.4.1'
subnet = '255.255.255.0'
gateway = '192.168.4.1'
dns = '192.168.4.1'

# Initialize the Access Point
ap = WLAN(AP_IF)
ap.active(True)
ap.config(essid=ssid, password=password)
ap.ifconfig((ap_ip, subnet, gateway, dns))

print('Access Point initialized:')
print('SSID:', ssid)
print('IP Address:', ap.ifconfig()[0])

# Pin setup for stepper motor
IN1 = Pin(5, Pin.OUT)
IN2 = Pin(4, Pin.OUT)
IN3 = Pin(0, Pin.OUT)
IN4 = Pin(2, Pin.OUT)

# Define the step sequence for the stepper motor (4-step sequence)
step_sequence = [
    [1, 0, 0, 1],
    [1, 0, 1, 0],
    [0, 1, 1, 0],
    [0, 1, 0, 1]
]

def step_motor(steps, delay, direction):
    if direction == 'backward':
        step_sequence.reverse()
    print("Starting motor with direction:", direction)
    for _ in range(steps):
        for step in step_sequence:
            IN1.value(step[0])
            IN2.value(step[1])
            IN3.value(step[2])
            IN4.value(step[3])
            sleep(delay)
    print("Motor sequence completed.")

def format_time():
    t = localtime()
    return (t[3], t[4])  # Returning hours and minutes as tuple (no seconds needed)

def web_page(sleep_time=5, status="Ready", last_action_time="Time: --:--", timers=[]):
    html = """<html>
    <head>
        <title>Smart Cat Bowl</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
    </head>
    <body>
        <div>
            <h1>Smart Cat Bowl</h1>
            <p>Set the sleep time to fill the bowl:</p>
            <form action="/start" method="GET">
                <input type="number" id="sleep_time" name="sleep_time" min="1" max="20" value="{0}">
                <input type="submit" value="Start Feeding">
            </form>
            <br><br>
            <h3>Set Timer</h3>
            <form action="/set_timer" method="GET">
                <label for="hour">Hour:</label>
                <input type="number" id="hour" name="hour" min="0" max="23" required>
                <label for="minute">Minute:</label>
                <input type="number" id="minute" name="minute" min="0" max="59" required>
                <input type="submit" value="Set Timer">
            </form>
            <h3>Timers</h3>
            <ul>
                {1}
            </ul>
            <h3>Last Action</h3>
            <div>{2}</div>
        </div>
    </body>
</html>
""".format(sleep_time, generate_timer_list(timers), last_action_time)
    return html

def generate_timer_list(timers):
    timer_list_html = ''
    for timer in timers:
        timer_list_html += "<li>{}:{} - <a href='/remove_timer?hour={}&minute={}'>(Remove)</a></li>".format(
            timer[0], timer[1], timer[0], timer[1])
    return timer_list_html

# Server settings
s = socket(AF_INET, SOCK_STREAM)
s.bind(('', 80))
s.listen(5)

# Default states
sleep_time = 5
status = "Ready"
last_action_time = "Time: --:--"
timers = []

while True:
    conn, addr = s.accept()
    print('Got a connection from %s' % str(addr))
    request = conn.recv(1024)
    request = str(request)

    # Handle start feeding action
    if '/start' in request:
        try:
            query_string = request.split(' ')[1]
            sleep_time = int(query_string.split('=')[1])
            if sleep_time < 1 or sleep_time > 20:
                sleep_time = 5
            print("Starting motor actions with sleep time:", sleep_time)
            for i in range(sleep_time):
                step_motor(8, 0.05, 'forward')
                step_motor(8, 0.05, 'backward')
                step_motor(1, 0.001, 'backward')

            status = "Feeding complete"
            last_action_time = "Last action: Time: {:02}:{:02}".format(*format_time())
            response = "Motor actions completed"
        except:
            response = "Invalid request"
        conn.send('HTTP/1.1 200 OK\n')
        conn.send('Content-Type: text/html\n')
        conn.send('Connection: close\n\n')
        conn.sendall(response)

    # Handle setting a timer
    elif '/set_timer' in request:
        try:
            # Extract hour and minute from request
            params = request.split(' ')[1].split('&')
            hour = int(params[0].split('=')[1])
            minute = int(params[1].split('=')[1])
            timers.append((hour, minute))  # Add the timer to the list
            print("Timer set for {}:{:02}".format(hour, minute))
            response = "Timer set successfully."
        except Exception as e:
            response = "Failed to set timer."
        conn.send('HTTP/1.1 200 OK\n')
        conn.send('Content-Type: text/html\n')
        conn.send('Connection: close\n\n')
        conn.sendall(response)

    # Handle removing a timer
    elif '/remove_timer' in request:
        try:
            params = request.split(' ')[1].split('&')
            hour = int(params[0].split('=')[1])
            minute = int(params[1].split('=')[1])
            timers = [timer for timer in timers if not (timer[0] == hour and timer[1] == minute)]
            response = "Timer removed successfully."
        except Exception as e:
            response = "Failed to remove timer."
        conn.send('HTTP/1.1 200 OK\n')
        conn.send('Content-Type: text/html\n')
        conn.send('Connection: close\n\n')
        conn.sendall(response)

    # Display the status page
    else:
        response = web_page(sleep_time, status, last_action_time, timers)
        conn.send('HTTP/1.1 200 OK\n')
        conn.send('Content-Type: text/html\n')
        conn.send('Connection: close\n\n')
        conn.sendall(response)

    conn.close()

    # Check if any timers match the current time and trigger motor action
    current_time = format_time()
    for timer in timers:
        if timer == current_time:
            print("Timer reached, starting motor.")
            step_motor(8, 0.05, 'forward')
            step_motor(8, 0.05, 'backward')
            step_motor(1, 0.001, 'backward')
            timers.remove(timer)  # Remove the timer once it's triggered

    #sleep(10)  # Sleep to avoid 100% CPU usage

