# Runs on the laptop: pip install pygame pyserial
# Move the ball with the ESP32 joystick. Change PORT to your board's port.
import pygame
import serial

PORT = "COM5"
link = serial.Serial(PORT, 115200, timeout=0)

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()
x, y = 320, 240
jx = jy = 32768
color = (40, 120, 255)
buf = b""

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    buf += link.read(link.in_waiting or 1)
    while b"\n" in buf:
        line, buf = buf.split(b"\n", 1)
        parts = line.strip().split(b",")
        if len(parts) == 4:
            try:
                jx, jy, sw, a = (int(p) for p in parts)
            except ValueError:
                continue
            color = (255, 80, 80) if a else (40, 120, 255)

    x += (jx - 32768) / 6000
    y += (jy - 32768) / 6000
    x = max(20, min(620, x))
    y = max(20, min(460, y))

    screen.fill((15, 20, 35))
    pygame.draw.circle(screen, color, (int(x), int(y)), 20)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
