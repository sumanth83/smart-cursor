import pyautogui
import time

def auto_click(x, y, delay=1):
    while True:
        pyautogui.moveTo(x, y, duration=1)
        pyautogui.click()
        time.sleep(delay)
        pyautogui.moveTo(1395, 533, duration=1)
        time.sleep(delay)

# Call the function
auto_click(1305, 435, delay=5)