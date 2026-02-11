from agents import AgentHooks, Agent, RunContextWrapper
from state import TravelState
from openai import OpenAI
from helpers.memory_utils import render_frontmatter, render_global_memories_md, render_session_memories_md

class MemoryHooks(AgentHooks[TravelState]):
    def __init__(self, client: OpenAI):
        self.client = client

    async def on_start(self, ctx: RunContextWrapper[TravelState], agent: Agent) -> None:
        
        ctx.context.system_frontmatter = render_frontmatter(ctx.context.profile)
        ctx.context.global_memories_md = render_global_memories_md((ctx.context.global_memory or {}).get("notes", []))

        # ✅ inject session notes only after a trim event
        if ctx.context.inject_session_memories_next_turn:
            ctx.context.session_memories_md = render_session_memories_md(
                (ctx.context.session_memory or {}).get("notes", [])
            )            
        else:
            ctx.context.session_memories_md = ""