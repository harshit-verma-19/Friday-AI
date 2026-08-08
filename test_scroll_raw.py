import time

import pyautogui

from controllers.desktop.desktop_engine import DesktopEngine

desktop = DesktopEngine()

print("Looking for Notepad...")

windows = desktop.windows.list()

matches = [
    window
    for window in windows
    if "notepad" in window.lower()
]

if not matches:
    print("Notepad not found.")
    print("Visible windows:")
    for window in windows:
        print(f"  - {window}")
    raise SystemExit(1)

title = matches[0]

print(f"Found: {title}")

if not desktop.windows.focus(title):
    print("Could not focus Notepad.")
    raise SystemExit(1)

print("Notepad focused.")

# Get the actual window position using pyautogui.
window = pyautogui.getWindowsWithTitle(title)[0]

left = window.left
top = window.top
width = window.width
height = window.height

# Put the mouse inside the Notepad client area.
x = left + width // 2
y = top + height // 2

pyautogui.moveTo(x, y, duration=0.3)

print(f"Mouse moved to: {x}, {y}")
print("Scrolling in 2 seconds...")

time.sleep(2)

pyautogui.scroll(-5)

print("RAW SCROLL COMPLETE")