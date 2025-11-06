from typing import List
from .embeddings import build_faiss_index, query_faiss
from .ollama_wrapper import ollama_available, call_ollama


def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50) -> List[str]:
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
        i += max(1, chunk_size - overlap)
    return chunks


class RAGIndex:
    def __init__(self):
        self.texts = []
        self.meta = []
        self.index = None
        self.vectors = None
        self.doc_names = set()

    def add_document(self, doc_name: str, doc_text: str):
        if doc_name in self.doc_names:
            return

        self.doc_names.add(doc_name)

        chunks = chunk_text(doc_text)
        for i, c in enumerate(chunks):
            self.texts.append(c)
            self.meta.append({"source": doc_name, "chunk": i})

        if self.texts:
            self.index, self.vectors = build_faiss_index(self.texts)

    def query(self, question: str, top_k: int = 3):
        if not self.index or not self.vectors:
            return []

        results = query_faiss(self.index, self.vectors, self.texts, question, top_k=top_k)
        return [
            {"text": self.texts[i], "meta": self.meta[i], "score": score}
            for i, score in results
        ]


def answer_with_rag(rag_index: RAGIndex, question: str, top_k: int = 3) -> str:
    hits = rag_index.query(question, top_k=top_k)
    if not hits:
        return "No relevant content found in your documents."

    context = "\n\n".join(
        f"Source: {h['meta']['source']}\n{h['text']}"
        for h in hits
    )

    if ollama_available():
        prompt = (
            "You are an assistant that answers ONLY using the context. "
            "If the answer cannot be found, respond: \"I couldn't find a clear answer in the provided documents.\"\n\n"
            f"CONTEXT:\n{context}\n\n"
            f"QUESTION: {question}\nANSWER:"
        )
        out = call_ollama("gemma2", prompt, max_tokens=256, temperature=0.1)

        if out and out.strip():
            return out.strip()

    # Reliable fallback to ensure UI response
    return hits[0]["text"][:300] + "..."
