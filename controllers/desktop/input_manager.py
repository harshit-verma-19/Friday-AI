"""
Desktop input manager.
"""


class InputManager:

    def __init__(self, backend):

        self._backend = backend

    def hotkey(
        self,
        *keys: str,
    ):

        self._backend.hotkey(*keys)
