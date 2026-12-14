# Nordic UART service: send "on" / "off" from nRF Connect or Serial Bluetooth Terminal
import bluetooth
import struct
from machine import Pin
from micropython import const

_IRQ_CENTRAL_CONNECT = const(1)
_IRQ_CENTRAL_DISCONNECT = const(2)
_IRQ_GATTS_WRITE = const(3)

UART_UUID = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
UART_TX = (bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"), bluetooth.FLAG_NOTIFY)
UART_RX = (bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"), bluetooth.FLAG_WRITE)
UART_SERVICE = (UART_UUID, (UART_TX, UART_RX))

led = Pin(2, Pin.OUT)
ble = bluetooth.BLE()
ble.active(True)
((tx, rx),) = ble.gatts_register_services((UART_SERVICE,))
conns = set()

def advertise():
    name = b"ESP32-LED"
    payload = struct.pack("BBB", 2, 0x01, 0x06) + struct.pack("BB", len(name) + 1, 0x09) + name
    ble.gap_advertise(100000, adv_data=payload)

def send(text):
    for c in conns:
        ble.gatts_notify(c, tx, text)

def irq(event, data):
    if event == _IRQ_CENTRAL_CONNECT:
        conns.add(data[0])
    elif event == _IRQ_CENTRAL_DISCONNECT:
        conns.discard(data[0])
        advertise()
    elif event == _IRQ_GATTS_WRITE:
        cmd = ble.gatts_read(rx).decode().strip().lower()
        if cmd == "on":
            led.on()
        elif cmd == "off":
            led.off()
        send("LED " + ("ON" if led.value() else "OFF"))

ble.irq(irq)
advertise()
print("Waiting for a phone...")
