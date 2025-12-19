import hashlib
import numpy as np
from app.settings import settings

def _seed_from_text(text: str) -> int:
    h = hashlib.sha256(text.encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big", signed=False)

def embed_texts(texts: list[str]) -> list[list[float]]:
    dim = settings.embedding_dim
    vecs: list[list[float]] = []
    for t in texts:
        rng = np.random.default_rng(_seed_from_text(t))
        v = rng.normal(size=dim).astype(np.float32)
        # normalize for cosine distance
        v /= (np.linalg.norm(v) + 1e-8)
        vecs.append(v.tolist())
    return vecs

def pgvector_literal(vec: list[float]) -> str:
    # pgvector accepts: '[0.1, 0.2, ...]'
    return "[" + ",".join(f"{x:.6f}" for x in vec) + "]"
