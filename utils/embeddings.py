# utils/embeddings.py
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
import math
from typing import List, Tuple

# Choose a light, fast embedding model
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

_model = None

def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBED_MODEL)
    return _model

def embed_texts(texts: List[str]) -> np.ndarray:
    model = _get_model()
    return model.encode(texts, show_progress_bar=False, convert_to_numpy=True)

def build_faiss_index(texts: List[str]) -> Tuple[faiss.IndexFlatIP, np.ndarray]:
    """
    Build FAISS index for texts and return (index, vectors).
    We'll use inner-product on normalized vectors (equivalent to cosine).
    """
    vecs = embed_texts(texts)
    # Normalize
    faiss.normalize_L2(vecs)
    dim = vecs.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(vecs)
    return index, vecs

def query_faiss(index, vectors, texts: List[str], query: str, top_k: int = 3) -> List[Tuple[int, float]]:
    qvec = embed_texts([query])
    faiss.normalize_L2(qvec)
    scores, idxs = index.search(qvec, top_k)
    results = []
    for i, s in zip(idxs[0], scores[0]):
        results.append((i, float(s)))
    return results
