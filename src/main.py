import pyautogui
import time

pyautogui.PAUSE = 0.7

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# acessar sistema
pyautogui.write("https://exemplo.com/") #website link
pyautogui.press("enter")

time.sleep(3)