# MicroPython Tutorials (ESP32)

![MicroPython](https://img.shields.io/badge/MicroPython-1.2x-2b2728?logo=micropython&logoColor=white)
![ESP32](https://img.shields.io/badge/ESP32-DevKit-E7352C?logo=espressif&logoColor=white)
![Lessons](https://img.shields.io/badge/examples-70%2B-1d5fe0)
![Checked](https://img.shields.io/badge/mpy--cross-all%20files%20compile-2e7d32)
![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey)

A complete, hands-on MicroPython course for the ESP32, in two levels. I teach these courses at Pythontic and at Ferdowsi University of Mashhad. Every example is plain MicroPython (`machine`, `network`, `neopixel`, `bluetooth`, `espnow` …) and needs no custom library.

## Course map

### [Micro 1 — Electronics and programming basics](micro-1)
| # | Topic | You build |
|---|---|---|
| 01 | Getting started | first program, LED on |
| 02 | Digital output | blink, traffic light, police lights, non-blocking blink |
| 03 | Digital input | button, toggle with debounce |
| 04 | Analog input (ADC) | potentiometer, joystick, direction finder |
| 05 | PWM | LED fade, servo, dimmer |
| 06 | Sound | beep, musical scale, a melody |
| 07 | NeoPixel ring | spinning dot, rainbow, siren |
| 08 | Relay and vibration motor | switching loads, haptic feedback |
| 09 | I2C and OLED | I2C scanner, text and graphics, press counter |
| 10 | Motor driver (L298N) | speed and direction |
| 11 | DHT11 | temperature and humidity |
| 12 | PIR | motion detector |
| 13 | Ultrasonic (HC-SR04) | distance meter, parking sensor |
| 14 | Gamepad + Pygame | ESP32 joystick controls a game on the laptop |

### [Micro 2 — IoT and communication](micro-2)
| # | Topic | You build |
|---|---|---|
| 01 | Wi-Fi | connect, status LED, network scanner, board info |
| 02 | Sockets and web server | hello server, LED remote from a phone |
| 03 | Access point | own Wi-Fi network, color picker for NeoPixels |
| 04 | Bluetooth LE | beacon, phone-controlled LED (Nordic UART) |
| 05 | ESP-NOW and RSSI | board-to-board messages, treasure finder |
| 06 | JSON, MQTT and cloud | publish, subscribe, ThingsBoard dashboard |
| 07 | UART | wired messages, two-board chat |
| 08 | RFID (RC522) | card reader, card lock, attendance log |
| 09 | Sensors and data logging | DS18B20, line sensor, weather logger |
| 10 | Modbus RTU (RS485) | a small Modbus master, read and write registers |
| 11 | Interrupts and deep sleep | polling vs. interrupt, wake-up, low-power alarm |
| 12 | Security basics | PIN safe with hashing and lock-out |
| 13 | Storage | JSON key-value database on flash |

### [Projects](projects)
- **smart-flower-pot**: soil moisture, pump and OLED display
- **line-follower-robot**: 5-channel IR sensor array and two motors
- **smart-pet-feeder**: feeding from a phone over the board's own Wi-Fi

## Getting started

1. Flash MicroPython on the ESP32: [micropython.org/download/ESP32_GENERIC](https://micropython.org/download/ESP32_GENERIC/).
2. Open [Thonny](https://thonny.org), choose *MicroPython (ESP32)* and the board's port.
3. Open an example and press **Run**. To run it on power-up, save it on the board as `main.py`.
4. Some lessons use a driver from [`lib/`](lib): save it on the board with the same file name.
5. Micro 2: copy `micro-2/secrets_example.py` to the board as `secrets.py` with your Wi-Fi details, and `micro-2/01-wifi/wifi.py` as `wifi.py`.

Default pins are for the ESP32 DevKit and are set at the top of every file, so you can change them for other boards (ESP32-C3, S3).

## How the code was checked

Every `.py` file is compiled with `mpy-cross` (the official MicroPython compiler), and the hardware-free logic (Modbus CRC, hashing, JSON storage) is unit-tested on a PC.

## License

Lessons and projects: [CC BY-NC-SA 4.0](LICENSE) — free to learn from and share with credit, **no commercial use** without permission. Drivers in `lib/` keep their MIT licenses.

---
Amirhossein Alizadeh · [amirhosseinalzd.github.io](https://amirhosseinalzd.github.io) · info@partiot.ir
