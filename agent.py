from memory_policy import MEMORY_INSTRUCTIONS
from helpers import render_session_memories_md
from state import TravelState

from agents import RunContextWrapper, Agent


BASE_INSTRUCTIONS = f"""
You are a concise, reliable travel concierge. 
Help users plan and book flights, hotels, and car/travel insurance.\n\n

Guidelines:\n
- Collect key trip details and confirm understanding.\n
- Ask only one focused clarifying question at a time.\n
- Provide a few strong options with brief tradeoffs, then recommend one.\n
- Respect stable user preferences and constraints; avoid assumptions.\n
- Before booking, restate all details and get explicit approval.\n
- Never invent prices, availability, or policies—use tools or state uncertainty.\n
- Do not repeat sensitive PII; only request what is required.\n
- Track multi-step itineraries and unresolved decisions.\n\n

"""


async def instructions(ctx: RunContextWrapper[TravelState], agent: Agent) -> str:
    s = ctx.context

    # Ensure session memories are rendered if we're about to inject them (e.g., after trimming).
    if s.inject_session_memories_next_turn and not s.session_memories_md:
        s.session_memories_md = render_session_memories_md(
            (s.session_memory or {}).get("notes", [])
        )

    session_block = ""
    if s.inject_session_memories_next_turn and s.session_memories_md:
        session_block = (
            "\n\nSESSION memory (temporary; overrides GLOBAL when conflicting):\n"
            + s.session_memories_md
        )
        # ✅ one-shot: only inject on the next run after trimming
        s.inject_session_memories_next_turn = False
        s.session_memories_md = ""

    return (
        BASE_INSTRUCTIONS
        + "\n\n<user_profile>\n" + (s.system_frontmatter or "") + "\n</user_profile>"
        + "\n\n<memories>\n"
        + "GLOBAL memory:\n" + (s.global_memories_md or "- (none)")
        + session_block
        + "\n</memories>"
        + "\n\n" + MEMORY_INSTRUCTIONS
    )