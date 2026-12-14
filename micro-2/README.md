# Micro 2 — IoT and communication

## Before you start

1. Copy `secrets_example.py` to the board as **`secrets.py`** and fill in your Wi-Fi name and password. It is ignored by git, so your password never reaches GitHub.
2. Copy `01-wifi/wifi.py` to the board as **`wifi.py`**: most lessons use `wifi.connect()`.
3. MQTT lessons need `umqtt.simple`: `mpremote mip install umqtt.simple`
4. RFID lessons need `lib/mfrc522.py` on the board.
5. Modbus lessons need `10-modbus/modbus_rtu.py` on the board.

## Notes

- ESP-NOW (lesson 05) needs two boards. Run `receiver.py` first to see its MAC address.
- Deep sleep with `wake_on_ext0` (lesson 11) works on the classic ESP32. ESP32-C3 uses `esp32.wake_on_gpio` instead.
- The PIN in `12-security/safe_lock.py` is stored only as a SHA-256 hash. Ask your teacher for the demo PIN, or create your own hash.
