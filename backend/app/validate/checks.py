def validate_blueprint(bp: dict) -> dict:
    errors = []

    # 1) Non-empty structure
    if not bp.get("scenes"):
        errors.append({"code": "nonempty_structure", "msg": "No scenes generated."})

    # 2) Citation coverage: every scene must have citations
    for s in bp.get("scenes", []):
        if not s.get("citations"):
            errors.append({"code": "citation_coverage", "msg": f"Scene {s.get('scene_id')} has no citations."})

    return {
        "passed": len(errors) == 0,
        "errors": errors,
        "suggested_fixes": [
            "Increase retrieval_k",
            "Ensure generator attaches at least 1 citation per scene/beat"
        ] if errors else []
    }
