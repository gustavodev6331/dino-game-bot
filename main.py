import pyautogui as pag
import time

time.sleep(5)
while True:
    screenshot = pag.screenshot()

    region = screenshot.crop((0, 800, 2940, 1200))

    pixels = region.load()

    x, y = pag.position()

    # print(f'X: {x}, Y: {y}')
    #
    # print(pixels[1714, 304])

    # Detection point
    pixel = pixels[602, 272]


    if pixel[:3] == (83, 83, 83):
        print("Obstacle detected!")


# Detection area
for x in range(350, 450, 10):
    for y in range(250, 350, 10):
        pixel = pixels[x, y]

        if pixel[:3] == (83, 83, 83):
            print(f"Obstacle detected at: X={x}, Y={y}")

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