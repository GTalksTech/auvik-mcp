"""The whole tool list fits a 5,000-token budget.

Every MCP client loads each tool's name, description and input schema into the
model's context before the first question, so this cost is paid by every
conversation, Auvik question or not. Some agents cap it per server (NetClaw:
5,000 tokens). Counted with the same pessimistic estimate NetClaw's manifest
tests use, 3.4 characters per token, so a pass here cannot be an optimistic one.

If a new tool or a longer description pushes this over, tighten wording
elsewhere rather than raising the ceiling."""
from __future__ import annotations

import json

CEILING_TOKENS = 5000


async def test_tool_manifest_fits_5000_tokens():
    import server

    tools = await server.mcp.list_tools()
    payload = json.dumps([
        {"name": t.name, "description": t.description or "", "inputSchema": t.parameters}
        for t in tools
    ])
    estimate = int(len(payload) / 3.4)
    assert estimate <= CEILING_TOKENS, f"tool manifest is ~{estimate} tokens, over {CEILING_TOKENS}"
