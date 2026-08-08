from controllers.desktop.desktop_engine import DesktopEngine

desktop = DesktopEngine()

print("Looking for Notepad...")

bounds = desktop.windows.get_bounds("Notepad")

if bounds is None:
    print("Notepad not found.")
    raise SystemExit(1)

print(f"Bounds: {bounds}")

print("Moving to center of Notepad...")

desktop.mouse.move_relative_to_window(
    bounds,
    0.5,
    0.5,
)

print("RELATIVE MOUSE TEST PASSED")
