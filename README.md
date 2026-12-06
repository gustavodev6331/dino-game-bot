# Chrome Dino Game Bot

A Python automation project that plays the Chrome Dino game by detecting obstacles on the screen and automatically jumping over them.

<img width="1247" height="620" alt="Screenshot 2026-12-06 at 4 59 12 PM" src="https://github.com/user-attachments/assets/02c6f15a-e44e-4773-bc24-7110eeb7a1be" />

<img width="1277" height="720" alt="Screenshot 2026-12-06 at 4 59 25 PM" src="https://github.com/user-attachments/assets/81b46070-a50c-4ee6-85ee-b88a3e7e5c0a" />


## Features

- Captures a specific region of the screen using MSS.
- Processes screenshot data with NumPy.
- Detects obstacles by analyzing dark pixels.
- Identifies obstacle positions using pixel coordinates.
- Automatically presses the spacebar using PyAutoGUI.
- Prevents repeated jumps for the same detected obstacle.

## Technologies

- Python
- MSS
- NumPy
- PyAutoGUI

## How It Works

1. Captures a predefined region of the game screen.
2. Converts the screenshot into a NumPy array.
3. Identifies dark pixels to detect obstacles.
4. Counts detected pixels and determines whether an obstacle is present.
5. Tracks the leftmost position of the obstacle.
6. Presses the spacebar when the obstacle reaches the configured trigger position.
7. Continues monitoring the screen for upcoming obstacles.

## Installation

Clone the repository:

```bash
git clone https://github.com/gustavodev6331/dino-game-bot.git
```

Navigate to the project directory:

```bash
cd dino-game-bot
```

Install the dependencies:

```bash
pip install mss numpy pyautogui
```

## Usage

1. Open the Chrome Dino game.
2. Run the Python script.
3. Switch to the game during the startup countdown.
4. The bot will automatically detect obstacles and jump over them.

## Configuration

The detection region and jump timing can be adjusted through the following variables:

```python
X_START = 170
X_END = 460
Y_TOP = 515
Y_BOT = 570

MIN_DARK_PIXELS = 20
TRIGGER_X = 250
```

These values define the screen area monitored by the bot, the minimum number of dark pixels required for obstacle detection, and the horizontal position that triggers a jump.

**Note:** The detection coordinates are configured for the screen setup used during development and may need adjustment on other displays.

## What I Learned

- Screen capture and image processing with Python.
- Working with NumPy arrays and boolean masks.
- Pixel-based obstacle detection.
- Automating keyboard actions with PyAutoGUI.
- Using conditional logic and loops to build an automated system.
