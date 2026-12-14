from machine import ADC, I2C, Pin
from time import sleep
import ssd1306

# Function to draw the main menu on the OLED display
def draw_menu(selected_index):
    oled.fill(0)
    oled.text("Setting", 0, 0)
    for i, item in enumerate(menu_items):
        oled.text('> ' + item if i == selected_index else '  ' + item, 0, round((i+1.2) * 13))
    oled.show()

# Function to draw the submenu on the OLED display
def draw_submenu(items, selected_index):
    oled.fill(0)
    for i, item in enumerate(items):
        oled.text(str(items[selected_index]), 0, 0)
        oled.text('> ' + item if i == selected_index else '  ' + item, 0, round((i+1.1) * 15))
    oled.show()

# Function to perform the selected action from the menu
def perform_action(selected_option):
    global in_submenu, sub_index
    in_submenu = True
    sub_index = 0
    if selected_option == 0:  # Theme option
        draw_submenu(theme_items, sub_index)
    elif selected_option == 1:  # Time option
        draw_submenu(time_items, sub_index)
    elif selected_option == 2:  # Soil Moisture option
        draw_submenu(moisture_items, sub_index)
    else:  # Exit
        oled.fill(0)
        oled.text("Exiting...", 0, 20)
        oled.show()
        sleep(2)
        return True

# Initialize menu items
menu_items = ["Theme", "Time", "Soil Moisture", "Exit"]
theme_items = ['Theme1', 'Theme2']
time_items = ['3s', '5s', '7s', '11s']
moisture_items = ['5%', '15%', '30%']

# Initialize variables
selected_index = 0
sub_index = 0
in_submenu = False
default_theme = "Theme2"
selected_time = 3  # Default to 3 seconds
selected_moisture = 5  # Default to 5%
time = 0.5

# Initialize motor pin and set motor OFF at the start
motor_pins = Pin(10, Pin.OUT)
motor_pins.on()  # Ensure the motor is off at the start of the program

# Initialize I2C, OLED, sensor, and buttons
i2c = I2C(scl=Pin(5), sda=Pin(4))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
sensor = ADC(0)

up_button = Pin(2, Pin.IN, Pin.PULL_UP)
down_button = Pin(0, Pin.IN, Pin.PULL_UP)
select_button = Pin(3, Pin.IN, Pin.PULL_UP)

led1 = Pin(15, Pin.OUT)
led2 = Pin(16, Pin.OUT)

# Welcome screen
while True:
    oled.text("Welcome!", 30, 32)
    led2.on()
    led1.off()

    if select_button.value() == 0:
        break

    oled.show()

# Progress bar animation
c = 0
while 1:
    led1.on()
    led2.off()
    c += 2
    percent = str(c) + "%"
    oled.text(percent, 55, 7)
    oled.fill_rect(15, 25, c, 20, 1)
    oled.show()
    oled.fill(0)

    if c == 100:
        break

    sleep(0.01)

led1.off()
led2.off()

# Main loop
while True:
    sleep(1)
    t = 0

    while True:
        t += 1

        if select_button.value() == 0:
            break

        moisture_value = 1024 - sensor.read()
        moisture_period = 1024 - 400
        moisture_percentage = (moisture_value / moisture_period) * 100

        oled.fill(0)
        oled.text("Soil Moisture:", 0, 0)
        oled.text("{:.2f}%".format(moisture_percentage), 40, 20)

        if moisture_percentage < selected_moisture:
            oled.text("Need Water!", 12, 40)
            motor_pins.off()  # Turn on motor
            led1.on()

            # Display a loading bar while motor is on
            for i in range(0, 128, 16):
                oled.fill_rect(0, 50, i, 10, 1)  # Draw loading bar
                oled.show()
                sleep(selected_time / 8.0)  # Loading time divided by 8 steps
            
            motor_pins.on()  # Turn off motor after selected time
            oled.fill(0)
            oled.text("Watering Done", 12, 40)
            oled.show()
            led1.off()
            sleep(2)
        else:
            oled.text("Soil OK", 12, 40)
            motor_pins.on()  # Ensure motor is off
            oled.show()

    oled.fill(0)
    oled.show()

    # Menu control loop
    while True:
        sleep(0.1)

        if in_submenu:
            if not up_button.value():  # If up button is pressed
                if menu_items[selected_index] == "Theme":
                    sub_index = (sub_index - 1) % len(theme_items)
                elif menu_items[selected_index] == "Soil Moisture":
                    sub_index = (sub_index - 1) % len(moisture_items)
                else:
                    sub_index = (sub_index - 1) % len(time_items)

                if menu_items[selected_index] == "Theme":
                    draw_submenu(theme_items, sub_index)
                elif menu_items[selected_index] == "Time":
                    draw_submenu(time_items, sub_index)
                else:
                    draw_submenu(moisture_items, sub_index)
                sleep(0.3)

            if not down_button.value():  # If down button is pressed
                if menu_items[selected_index] == "Theme":
                    sub_index = (sub_index + 1) % len(theme_items)
                elif menu_items[selected_index] == "Soil Moisture":
                    sub_index = (sub_index + 1) % len(moisture_items)
                else:
                    sub_index = (sub_index + 1) % len(time_items)

                if menu_items[selected_index] == "Theme":
                    draw_submenu(theme_items, sub_index)
                elif menu_items[selected_index] == "Time":
                    draw_submenu(time_items, sub_index)
                else:
                    draw_submenu(moisture_items, sub_index)
                sleep(0.3)

            if not select_button.value():  # If select button is pressed
                if menu_items[selected_index] == "Theme":
                    selected_value = theme_items[sub_index]
                elif menu_items[selected_index] == "Time":
                    selected_value = time_items[sub_index]
                else:  # Soil Moisture
                    selected_value = moisture_items[sub_index]
                oled.fill(0)
                if menu_items[selected_index] == "Theme":
                    default_theme = {'Theme1': "Theme1", 'Theme2': "Theme2"}.get(selected_value, default_theme)
                    if default_theme == "Theme1":
                        oled.invert(1)
                    else:
                        oled.invert(0)
                    oled.show()
                elif menu_items[selected_index] == "Soil Moisture":
                    selected_moisture = {'5%': 5, '15%': 15, '30%': 30}.get(selected_value, selected_moisture)
                else:  # Time
                    selected_time = {'3s': 3, '5s': 5, '7s': 7, '11s': 11}.get(selected_value, selected_time)
                oled.text("Set: " + selected_value, 0, 20)
                oled.show()
                sleep(2)
                in_submenu = False
                selected_index = 0
                draw_menu(selected_index)

        else:
            if not up_button.value():  # If up button is pressed
                selected_index = (selected_index - 1) % len(menu_items)
                draw_menu(selected_index)
                sleep(0.3)

            if not down_button.value():  # If down button is pressed
                selected_index = (selected_index + 1) % len(menu_items)
                draw_menu(selected_index)
                sleep(0.3)

            if not select_button.value():  # If select button is pressed
                is_exit = perform_action(selected_index)
                sleep(0.5)
                if is_exit == True:
                    break
