import time
import pyautogui

print("Open Notepad and type some text.")
input("When ready, press Enter here...")

print("Sending Ctrl+A in 2 seconds...")
time.sleep(2)

pyautogui.hotkey("ctrl", "a")

print("Hotkey sent.")
