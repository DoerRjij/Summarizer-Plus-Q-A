from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer
from .text_cleaner import clean_text, improve_readability
import subprocess


def ollama_generate(prompt: str, model: str = "llama3.2", max_tokens: int = 300, temperature: float = 0.2) -> str:
    """Generate LLM output via Ollama. Safe wrapper with error handling."""
    try:
        cmd = [
            "ollama", "run", model,
            f"--num-predict={max_tokens}",
            f"--temperature={temperature}"
        ]

        result = subprocess.run(
            cmd,
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=60,
            check=False
        )

        if result.returncode != 0:
            return f"[Ollama error] {result.stderr.decode('utf-8').strip()}"

        return result.stdout.decode("utf-8").strip()

    except FileNotFoundError:
        return "[Ollama not installed]"
    except subprocess.TimeoutExpired:
        return "[Ollama timeout]"
    except Exception as e:
        return f"[Unexpected Ollama error] {e}"


def summarize_text(text: str, num_sentences: int = 5, use_llm: bool = False) -> str:
    """Extractive summary (TextRank) + optional LLM refinement."""
    if not text or len(text.split()) < 30:
        return text

    # ✅ Clean text and extract summary
    cleaned = clean_text(text)
    parser = PlaintextParser.from_string(cleaned, Tokenizer("english"))
    summarizer = TextRankSummarizer()
    sentences = summarizer(parser.document, num_sentences)
    extractive = " ".join(str(s) for s in sentences)
    extractive = improve_readability(extractive)

    # ✅ Optional LLM refinement
    if use_llm:
        prompt = (
            "Rewrite the following extractive summary into a concise, "
            "clear, and professional paragraph. Keep all key meaning:\n\n"
            f"{extractive}"
        )
        refined = ollama_generate(prompt)
        return refine_output(refined, extractive)

    return extractive


def refine_output(model_output: str, fallback: str) -> str:
    """Use fallback summary if the model output contains an error message."""
    if not model_output or model_output.startswith("[Ollama"):
        return fallback
    return model_output.strip()
