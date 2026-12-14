# Send DHT11 data to a ThingsBoard dashboard over MQTT
from umqtt.simple import MQTTClient
from machine import Pin
import dht
import json
import time
import secrets
import wifi

sensor = dht.DHT11(Pin(4))
wifi.connect()
client = MQTTClient(b"esp32-dht", "thingsboard.cloud", user=secrets.THINGSBOARD_TOKEN, password="")
client.connect()

while True:
    try:
        sensor.measure()
        payload = {"temperature": sensor.temperature(), "humidity": sensor.humidity()}
        client.publish(b"v1/devices/me/telemetry", json.dumps(payload))
        print("sent", payload)
    except OSError as err:
        print("error:", err)
    time.sleep(10)
