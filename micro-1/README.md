# Micro 1 — Electronics and programming basics

Run the folders in order. Each file is one small step; the last file of a folder is usually the challenge.

## Wiring (ESP32 DevKit)

| Part | Pin |
|---|---|
| On-board LED | 2 |
| Extra LEDs (red, yellow, green) | 18, 5, 19 |
| Button (to GND) | 15 |
| Potentiometer / joystick X | 34 |
| Joystick Y, switch | 35, 32 |
| Buzzer | 23 |
| NeoPixel ring (12 LEDs), DHT11 | 4 |
| Servo | 13 |
| Relay, vibration motor | 26, 27 |
| I2C OLED (SCL, SDA) | 22, 21 |
| L298N (ENA, IN1, IN2) | 14, 27, 26 |
| PIR | 13 |
| HC-SR04 (TRIG, ECHO) | 5, 18 |

GPIO 34 and 35 are input-only, which is fine for analog sensors. Use a voltage divider on the HC-SR04 ECHO pin (5 V).
