import pyautogui
import time

# inputs
INPUT_BOX = (3913, 889)
ADD_BOX = (3809, 889)
# data to enter
data = []
for i in range(9999):
    val = f"{i:04d}"
    data.append(val)

# wait so you can open the correct application
print("Starting in 3 seconds...")
time.sleep(3)

for number in data:

    pyautogui.click(INPUT_BOX)
    pyautogui.write(number, interval=0.02)

    pyautogui.click(ADD_BOX)

    # time.sleep(0.5)