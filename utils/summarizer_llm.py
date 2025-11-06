import subprocess
from typing import Optional

def ollama_generate(
    prompt: str,
    model: str = "llama3.2",
    max_tokens: int = 300,
    temperature: float = 0.2
) -> Optional[str]:
    """
    Sends a prompt to a local Ollama model and returns its output.
    Uses stdin instead of --prompt for the most recent CLI.
    """
    try:
        # Build prompt with sampling controls
        full_prompt = f"{prompt}\n\n"  # newline important for some models

        result = subprocess.run(
            ["ollama", "run", model, f"--temperature={temperature}", f"--num-predict={max_tokens}"],
            input=full_prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=120,  # longer for large models
            check=True
        )

        # Clean up whitespace
        return result.stdout.decode("utf-8").strip()

    except subprocess.CalledProcessError as e:
        return e.stderr.decode("utf-8") or None
    except Exception:
        return None
