import time

import win32api
import win32con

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
    raise SystemExit(1)

title = matches[0]

print(f"Found: {title}")

if not desktop.windows.focus(title):
    print("Could not focus Notepad.")
    raise SystemExit(1)

print("Notepad focused.")

time.sleep(1)

print("Move your mouse into the Notepad text area.")

input("Press Enter after positioning the mouse...")

print("Scrolling down...")

win32api.mouse_event(
    win32con.MOUSEEVENTF_WHEEL,
    0,
    0,
    -5 * 120,
    0,
)

print("WIN32 SCROLL COMPLETE")