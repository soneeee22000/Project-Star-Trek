from sqlalchemy import text
from app.db import engine
from app.retrieval.embedder import embed_texts, pgvector_literal

def top_k_chunks(query: str, k: int = 8) -> list[dict]:
    qvec = embed_texts([query])[0]
    qlit = pgvector_literal(qvec)

    sql = """
    SELECT
      c.id AS chunk_id,
      c.text AS chunk_text,
      c.meta AS chunk_meta,
      (1 - (e.embedding <=> CAST(:q AS vector))) AS score
    FROM embeddings e
    JOIN chunks c ON c.id = e.chunk_id
    ORDER BY e.embedding <=> CAST(:q AS vector)
    LIMIT :k
    """
    with engine.begin() as conn:
        rows = conn.execute(text(sql), {"q": qlit, "k": k}).mappings().all()
    return [dict(r) for r in rows]
