"""
Window Guard.
"""

import time


class WindowGuard:

    def __init__(self, desktop):

        self._desktop = desktop

    def focus(
        self,
        title: str,
        timeout: float = 5.0,
    ) -> bool:

        start = time.perf_counter()

        while time.perf_counter() - start < timeout:

            if self._desktop.windows.focus(title):
                return True

            time.sleep(0.2)

        return False
