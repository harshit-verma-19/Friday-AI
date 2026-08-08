from controllers.desktop.desktop_engine import DesktopEngine

desktop = DesktopEngine()

print("Looking for Notepad...")

bounds = desktop.windows.get_bounds("Notepad")

if bounds is None:
    print("Notepad not found.")
    raise SystemExit(1)

left, top, right, bottom = bounds

print("Notepad bounds:")
print(f"  Left:   {left}")
print(f"  Top:    {top}")
print(f"  Right:  {right}")
print(f"  Bottom: {bottom}")

print(f"  Width:  {right - left}")
print(f"  Height: {bottom - top}")

print("WINDOW BOUNDS TEST PASSED")
