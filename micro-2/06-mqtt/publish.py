# Needs umqtt.simple:  mpremote mip install umqtt.simple
from umqtt.simple import MQTTClient
import machine
import ubinascii
import time
import json
import esp32
import secrets
import wifi

wifi.connect()
client_id = ubinascii.hexlify(machine.unique_id())
client = MQTTClient(client_id, secrets.MQTT_BROKER)
client.connect()
TOPIC = b"pythonteek/demo/telemetry"

while True:
    data = {"uptime_s": time.ticks_ms() // 1000, "chip_temp_c": esp32.mcu_temperature()}
    client.publish(TOPIC, json.dumps(data))
    print("sent", data)
    time.sleep(5)
