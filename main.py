import pyautogui as pag
import time

time.sleep(4)


def dino_on_floor(screenshot):
    dark_pixels = 0

    for x in range(180, 221):
        for y in range(1160, 1191):
            pixel = screenshot.getpixel((x, y))

            if pixel[:3] == (83, 83, 83):
                dark_pixels += 1

    return dark_pixels

last_jump = 0
jump_cooldown = 0.5

jumped_for_obstacle = False

while True:
    screenshot = pag.screenshot()

    # Check if Dino is on the floor
    floor_pixels = dino_on_floor(screenshot)
    on_floor = floor_pixels > 250

    region = screenshot.crop((0, 800, 2940, 1200))
    pixels = region.load()

    detected = False

    for y in range(230, 340, 3):
        pixel = pixels[750, y]

        if pixel[:3] == (83, 83, 83):
            detected = True
            break

    if not detected:
        jumped_for_obstacle = False

    if detected and not jumped_for_obstacle:
        current_time = time.time()

        if current_time - last_jump > jump_cooldown and on_floor:
            print(f"Jumping! | Pixels: {floor_pixels}")
            pag.press("space")
            last_jump = current_time
            jumped_for_obstacle = True

        elif not on_floor:
            print(f"Waiting for floor | Pixels: {floor_pixels}")

