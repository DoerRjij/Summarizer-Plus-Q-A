# utils/ollama_wrapper.py
import subprocess
from typing import Optional

def ollama_available() -> bool:
    """Check if `ollama` CLI is available."""
    try:
        subprocess.run(["ollama", "list"], capture_output=True, text=True, check=True)
        return True
    except Exception:
        return False

def call_ollama(model: str, prompt: str, max_tokens: int = 256, temperature: float = 0.2) -> Optional[str]:
    """
    Call Ollama model through CLI.
    Sends the prompt via stdin (✅ recommended for latest Ollama versions).
    """
    if not ollama_available():
        return None

    try:
        proc = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=False,
            timeout=90
        )
        if proc.returncode != 0:
            return None
        return proc.stdout.decode().strip()
    except Exception:
        return None
