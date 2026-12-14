from umqtt.simple import MQTTClient
from machine import Pin
import machine
import ubinascii
import secrets
import wifi

led = Pin(2, Pin.OUT)
TOPIC = b"pythonteek/demo/led"

def on_message(topic, msg):
    print(topic, msg)
    if msg == b"on":
        led.on()
    elif msg == b"off":
        led.off()

wifi.connect()
client = MQTTClient(ubinascii.hexlify(machine.unique_id()), secrets.MQTT_BROKER)
client.set_callback(on_message)
client.connect()
client.subscribe(TOPIC)
print("Waiting for messages on", TOPIC)

while True:
    client.wait_msg()
