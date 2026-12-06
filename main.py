
import time
import mss
import numpy as np
import pyautogui as pag

pag.PAUSE = 0

# Detection region
X_START = 170
X_END = 460
Y_TOP = 515
Y_BOT = 570

# Detection settings
MIN_DARK_PIXELS = 20
TRIGGER_X = 250

print("Open the game. Starting in 4 seconds...")
time.sleep(4)

jumped_for_obstacle = False

with mss.MSS() as sct:
    monitor = {
        "left": X_START,
        "top": Y_TOP,
        "width": X_END - X_START,
        "height": Y_BOT - Y_TOP
    }

    while True:
        screenshot = sct.grab(monitor)
        img = np.array(screenshot)[:, :, :3]

        mask = np.all(img < 120, axis=2)
        dark_pixels = np.count_nonzero(mask)

        columns = np.where(mask.any(axis=0))[0]

        detected = dark_pixels >= MIN_DARK_PIXELS

        if not detected:
            jumped_for_obstacle = False

        elif not jumped_for_obstacle:
            obstacle_left = columns[0]

            if obstacle_left <= TRIGGER_X:
                print(
                    f"Jumping! | "
                    f"Pixels: {dark_pixels} | "
                    f"X: {obstacle_left}"
                )

                pag.press("space")
                jumped_for_obstacle = True

        time.sleep(0.005)
