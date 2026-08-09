"""
Piper Text-to-Speech service for F.R.I.D.A.Y.
"""

from pathlib import Path
import subprocess
import tempfile
import sys


class PiperTTS:
    """Generates speech using the local Piper voice model."""

    def __init__(self, model_path: str) -> None:
        self._model_path = Path(model_path)

        if not self._model_path.exists():
            raise FileNotFoundError(f"Piper voice model not found: {self._model_path}")

        self._config_path = self._model_path.with_suffix(
            self._model_path.suffix + ".json"
        )

    def synthesize(self, text: str) -> str:
        """Generate a WAV file and return its path."""

        text = text.strip()

        if not text:
            raise ValueError("Cannot synthesize empty text.")

        output_dir = Path(tempfile.gettempdir()) / "friday_tts"
        output_dir.mkdir(parents=True, exist_ok=True)

        output_file = output_dir / "friday_response.wav"

        command = [
            sys.executable,
            "-m",
            "piper",
            "-m",
            str(self._model_path),
            "-c",
            str(self._config_path),
            "--length-scale",
            "0.85",
            "--sentence-silence",
            "0",
            "-f",
            str(output_file),
        ]

        subprocess.run(
            command,
            input=text,
            text=True,
            check=True,
            capture_output=True,
        )

        return str(output_file)
