from app.retrieval.search import top_k_chunks

def generate_blueprint(brief: str, k: int = 8) -> dict:
    hits = top_k_chunks(brief, k=k)
    citations = [{"chunk_id": h["chunk_id"], "score": float(h["score"])} for h in hits[: max(1, min(5, len(hits)))]]

    # super-thin “blueprint” structure (replace later with real LLM JSON)
    return {
        "brief": brief,
        "cast": [{"name": "PICARD", "role": "Captain", "canon_refs": []}],
        "locations": [{"name": "Bridge", "canon_refs": []}],
        "beats": [
            {"beat": "Anomaly detected", "supporting_citations": citations[:2]},
            {"beat": "Crew debate & decision", "supporting_citations": citations[1:3]},
            {"beat": "Twist / escalation", "supporting_citations": citations[2:4]},
        ],
        "scenes": [
            {
                "scene_id": "S1",
                "setting": "Bridge",
                "outline": ["Sensor spike", "Orders issued", "Tension rises"],
                "citations": citations[:3],
            }
        ],
        "tool_plan": {"retrieval_k": k, "validators": ["citation_coverage", "nonempty_structure"]},
        "retrieved_chunks": [{"chunk_id": h["chunk_id"], "meta": h["chunk_meta"]} for h in hits],
    }
