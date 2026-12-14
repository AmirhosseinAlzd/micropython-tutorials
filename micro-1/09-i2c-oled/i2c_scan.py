from machine import Pin, I2C

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
devices = i2c.scan()
print("Found", len(devices), "device(s)")
for addr in devices:
    print("  0x%02X" % addr)
