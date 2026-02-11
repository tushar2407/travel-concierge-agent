from datetime import datetime, timezone

def _today_iso_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT")