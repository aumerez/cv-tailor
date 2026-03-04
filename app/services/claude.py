import asyncio
import json
from typing import Any

import anthropic

from app.config import settings


_client: anthropic.Anthropic | None = None


def _get_client() -> anthropic.Anthropic:
    global _client
    if _client is None:
        _client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
    return _client


async def chat(system: str, user: str, max_tokens: int = 4096) -> str:
    def _call() -> str:
        resp = _get_client().messages.create(
            model=settings.claude_model,
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        return resp.content[0].text

    return await asyncio.to_thread(_call)


async def chat_json(system: str, user: str, max_tokens: int = 4096) -> dict[str, Any]:
    """Call Claude and parse the response as JSON."""
    raw = await chat(system, user + "\n\nRespond with valid JSON only.", max_tokens)
    # Strip markdown code fences if present
    text = raw.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        lines = lines[1:]  # remove opening fence
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines)
    return json.loads(text)
