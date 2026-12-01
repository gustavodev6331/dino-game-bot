import pyautogui as pag
import time

time.sleep(3)

screenshot = pag.screenshot()

# Coordenadas do cacto que encontramos anteriormente
pixel = screenshot.getpixel((1830, 1126))

print(pixel)

#white background:
# Mouse position: 403 489
# Screenshot pixel: 806 978
# Pixel color: (255, 255, 255, 255)

#dino:
# Mouse position: 103 553
# Screenshot pixel: 206 1106
# Pixel color: (83, 83, 83, 255)

#obstacle:
# Mouse position: 915 563
# Screenshot pixel: 1830 1126
# Pixel color: (83, 83, 83, 255)