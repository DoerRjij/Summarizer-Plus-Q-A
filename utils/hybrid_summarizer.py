# utils/hybrid_summarizer.py
from .summarizer import summarize_text  # extractive TextRank function
from .ollama_wrapper import ollama_available, call_ollama

# ✅ Make sure this matches the model installed in Ollama
OLLAMA_MODEL = "gemma2"  # update if your model differs

def hybrid_refine(text: str, num_sentences: int = 5, use_llm: bool = False) -> str:
    """
    1. Extractive summary using TextRank.
    2. Optional LLM refinement with Ollama to make it more coherent and natural.
    """
    base = summarize_text(text, num_sentences=num_sentences)

    if not base or not use_llm:
        return base  # Either no text or LLM refinement disabled

    # ✅ Check Ollama availability only when needed
    if not ollama_available():
        return base  # fallback

    # LLM rewrite instruction
    prompt = (
        "Rewrite this extractive summary into a concise, clear, and easy-to-read "
        "abstractive summary. Keep key details. Limit to about 3–5 sentences.\n\n"
        f"{base}\n\nRewritten summary:"
    )

    out = call_ollama(OLLAMA_MODEL, prompt, max_tokens=300, temperature=0.2)
    return out.strip() if out else base
