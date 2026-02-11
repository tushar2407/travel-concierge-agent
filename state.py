from dataclasses import dataclass, field
from typing import Any, Dict, List

@dataclass
class MemoryNote:
    text: str
    last_update_date: str
    keywords: List[str]


@dataclass
class TravelState:
    profile: Dict[str, Any] = field(default_factory=dict)

    # Long-term memory
    global_memory: Dict[str, Any] = field(default_factory=lambda: {"notes": []})

    # Short-term memory (staging for consolidation)
    session_memory: Dict[str, Any] = field(default_factory=lambda: {"notes": []})

    # Trip history (recent trips from DB)
    trip_history: Dict[str, Any] = field(default_factory=lambda: {"trips": []})

    # Rendered injection strings (computed per run)
    system_frontmatter: str = ""
    global_memories_md: str = ""
    session_memories_md: str = ""

    # Flag for triggering session injection after context trimming
    inject_session_memories_next_turn: bool = False
