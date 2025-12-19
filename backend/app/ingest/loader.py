from __future__ import annotations
import os
import json
import pandas as pd
from sqlalchemy import text
from app.db import engine
from app.retrieval.embedder import embed_texts

def _read_table(path: str) -> pd.DataFrame:
    if path.endswith(".parquet"):
        return pd.read_parquet(path)
    if path.endswith(".csv"):
        try:
            return pd.read_csv(path)
        except UnicodeDecodeError:
            # some public CSVs ship latin-1 or mixed encodings; fall back to latin-1
            return pd.read_csv(path, encoding="latin-1")
    raise ValueError("Unsupported file type. Use .csv or .parquet")

def _best_col(df: pd.DataFrame, candidates: list[str]) -> str | None:
    cols = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand in cols:
            return cols[cand]
    return None

def ingest_file(path: str, title: str | None = None, source: str | None = None) -> dict:
    if not os.path.exists(path):
        raise FileNotFoundError(path)

    df = _read_table(path)
    # common columns in script datasets vary; we try to map flexibly
    col_episode = _best_col(df, ["episode", "episode_title", "episode_name", "title"])
    col_season  = _best_col(df, ["season"])
    col_char    = _best_col(df, ["character", "speaker", "person"])
    col_text    = _best_col(df, ["text", "line", "dialogue", "content", "script"])

    if col_text is None:
        raise ValueError(f"Could not find a text/dialogue column. Columns: {list(df.columns)}")

    # group into "documents" by episode if possible, else one document
    if col_episode:
        groups = df.groupby(df[col_episode].fillna("UNKNOWN_EPISODE"))
    else:
        groups = [("TNG_FILE", df)]

    docs_inserted = 0
    chunks_inserted = 0

    with engine.begin() as conn:
        for ep, g in groups:
            doc_title = title or f"TNG: {ep}"
            meta = {}
            if col_season:
                meta["season_values"] = sorted([x for x in g[col_season].dropna().unique().tolist()][:10])

            doc_id = conn.execute(
                text("INSERT INTO documents (title, source, meta) VALUES (:t, :s, CAST(:m AS jsonb)) RETURNING id"),
                {"t": doc_title, "s": source or os.path.basename(path), "m": json.dumps(meta)}
            ).scalar_one()
            docs_inserted += 1

            # build a single large text block (speaker: line)
            lines = []
            for _, row in g.iterrows():
                speaker = str(row[col_char]).strip() if col_char and pd.notna(row[col_char]) else None
                line = str(row[col_text]).strip()
                if not line or line.lower() == "nan":
                    continue
                if speaker and speaker.lower() != "nan":
                    lines.append(f"{speaker.upper()}: {line}")
                else:
                    lines.append(line)

            big = "\n".join(lines)

            # simple chunking: ~1200 chars w/ overlap
            chunk_size = 1200
            overlap = 200
            chunks = []
            start = 0
            idx = 0
            while start < len(big):
                end = min(len(big), start + chunk_size)
                chunks.append((idx, big[start:end]))
                idx += 1
                start = max(end - overlap, end)

            texts = [c[1] for c in chunks]
            vecs = embed_texts(texts)

            for (chunk_index, chunk_text), vec in zip(chunks, vecs):
                chunk_id = conn.execute(
                    text("INSERT INTO chunks (document_id, chunk_index, text, meta) VALUES (:d, :i, :tx, CAST(:m AS jsonb)) RETURNING id"),
                    {"d": doc_id, "i": chunk_index, "tx": chunk_text, "m": json.dumps({"episode": str(ep)})}
                ).scalar_one()
                conn.execute(
                    text("INSERT INTO embeddings (chunk_id, embedding) VALUES (:cid, :emb)"),
                    {"cid": chunk_id, "emb": "[" + ",".join(f"{x:.6f}" for x in vec) + "]"}
                )
                chunks_inserted += 1

    return {"documents": docs_inserted, "chunks": chunks_inserted, "detected_columns": {
        "episode": col_episode, "season": col_season, "character": col_char, "text": col_text
    }}
