import yaml

def render_frontmatter(profile: dict) -> str:
    payload = {"profile": profile}
    y = yaml.safe_dump(payload, sort_keys=False).strip()
    return f"---\n{y}\n---"

def render_global_memories_md(global_notes: list[dict], k: int = 6) -> str:
    if not global_notes:
        return "- (none)"
    notes_sorted = sorted(global_notes, key=lambda n: n.get("last_update_date", ""), reverse=True)
    top = notes_sorted[:k]
    return "\n".join([f"- {n['text']}" for n in top])

def render_session_memories_md(session_notes: list[dict], k: int = 8) -> str:
    if not session_notes:
        return "- (none)"
    # keep most recent notes; if you have reliable dates you can sort
    top = session_notes[-k:]
    return "\n".join([f"- {n['text']}" for n in top])