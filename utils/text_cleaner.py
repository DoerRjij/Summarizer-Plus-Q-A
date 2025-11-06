import re
from textblob import TextBlob

def clean_text(text: str) -> str:
    """
    Remove reference junk & PDF artifacts while preserving content structure.
    """

    # Remove citation-style numbers [1], (2), {3}
    text = re.sub(r"\[\d+\]|\(\d+\)|\{\d+\}", "", text)

    # Remove copyright markers, footnotes, unusual unicode symbols
    text = re.sub(r"[†‡©®•∙✓►◄§¶¤#@]", "", text)

    # Remove invisible/unknown extraction artifacts
    text = re.sub(r"[^\x00-\x7F]+", " ", text)

    # Normalize whitespace but keep paragraphs
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def improve_readability(text: str) -> str:
    """Light punctuation fixes without damaging meaning."""
    text = re.sub(r'([.,;:!?])(\S)', r'\1 \2', text)
    return text
