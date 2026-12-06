
import time
import mss
import numpy as np
from PIL import Image

X_START = 170
X_END = 460
Y_TOP = 515
Y_BOT = 570

print("Open the game. Starting in 6 seconds...")
time.sleep(6)

saved_100 = False
saved_500 = False

with mss.MSS() as sct:
    monitor = {
        "left": X_START,
        "top": Y_TOP,
        "width": X_END - X_START,
        "height": Y_BOT - Y_TOP
    }

    start_time = time.perf_counter()

    while time.perf_counter() - start_time < 20:
        screenshot = sct.grab(monitor)
        img = np.array(screenshot)[:, :, :3]

        dark_pixels = np.sum(np.all(img < 120, axis=2))

        if dark_pixels >= 100 and not saved_100:
            Image.frombytes(
                "RGB",
                screenshot.size,
                screenshot.rgb
            ).save("detection_100.png")

            print(f"Saved detection_100.png | Pixels: {dark_pixels}")
            saved_100 = True

        if dark_pixels >= 500 and not saved_500:
            Image.frombytes(
                "RGB",
                screenshot.size,
                screenshot.rgb
            ).save("detection_500.png")

            print(f"Saved detection_500.png | Pixels: {dark_pixels}")
            saved_500 = True

        time.sleep(0.03)

print("Test finished!")
