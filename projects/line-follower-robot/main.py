from machine import Pin, PWM
from time import sleep

# پایه‌های ENA و ENB (PWM)
ENA = PWM(Pin(22), freq=1000)  # موتور راست
ENB = PWM(Pin(23), freq=1000)  # موتور چپ

MIN_SPEED = 350
MAX_SPEED = 1023

# مقداردهی اولیه پین‌های موتور 1 (راست)
def initialize_motor_pins_1():
    pin1 = Pin(5, Pin.OUT)   # IN1
    pin2 = Pin(18, Pin.OUT)  # IN2
    return pin1, pin2

# مقداردهی اولیه پین‌های موتور 2 (چپ)
def initialize_motor_pins_2():
    pin1 = Pin(19, Pin.OUT)  # IN3
    pin2 = Pin(21, Pin.OUT)  # IN4
    return pin1, pin2

# توابع حرکت موتور
def forward(motor_pins):
    motor_pins[0].value(1)
    motor_pins[1].value(0)

def stop_motor(motor_pins):
    motor_pins[0].value(0)
    motor_pins[1].value(0)

# تابع تغییر سرعت (بین MIN و MAX)
def set_speed(motor, speed):
    if speed < MIN_SPEED: speed = MIN_SPEED
    if speed > MAX_SPEED: speed = MAX_SPEED
    motor.duty(speed)

# راه‌اندازی موتورها
motor_pins_1 = initialize_motor_pins_1()  # راست
motor_pins_2 = initialize_motor_pins_2()  # چپ

# سنسورها (طبق ترتیب درست: 2=چپ‌ترین ... 13=راست‌ترین)
sensor_pins = [13, 12, 14, 26, 26]  # [چپ, کمی‌چپ, وسط, کمی‌راست, راست]
sensors = [Pin(pin, Pin.IN) for pin in sensor_pins]

# توابع حرکتی
def run():
    print("forward")
    set_speed(ENA, 600)   # سرعت متوسط
    set_speed(ENB, 600)
    forward(motor_pins_1)
    forward(motor_pins_2)

def left():
    print("left")
    set_speed(ENA, 800)   # موتور راست سریع‌تر
    set_speed(ENB, 400)   # موتور چپ کندتر
    forward(motor_pins_1)
    forward(motor_pins_2)

def right():
    print("right")
    set_speed(ENA, 400)   # موتور راست کندتر
    set_speed(ENB, 800)   # موتور چپ سریع‌تر
    forward(motor_pins_1)
    forward(motor_pins_2)

def stop():
    print("stop")
    stop_motor(motor_pins_1)
    stop_motor(motor_pins_2)
    set_speed(ENA, 0)
    set_speed(ENB, 0)

# حلقه اصلی
while True:
    values = [s.value() for s in sensors]  # [چپ, کمی‌چپ, وسط, کمی‌راست, راست]
    print("Sensors:", values)

    # الگوریتم پایه تعقیب خط
    if values == [0,0,1,0,0]:   # فقط وسط
        run()
    elif values in ([1,0,1,0,0],[1,0,0,0,0]):  # کمی/شدید چپ
        left()
    elif values in ([0,0,1,0,1],[0,0,0,0,1]):  # کمی/شدید راست
        right()
    elif values in ([1,1,0,0,0]):  # شدید چپ
        left()
    elif values in ([0,0,0,1,1]):  # شدید راست
        right()
    elif values == [0,0,0,0,0]:  # خط گم شد
        stop()
    else:
        run()  # حالت پیش‌فرض

    sleep(0.05)
