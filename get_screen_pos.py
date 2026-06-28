import pyautogui
import time

while True:
    x, y = pyautogui.position()
    print(f"\rX={x:4d}  Y={y:4d}")
    time.sleep(0.1)