import httpx
from .config import OPENROUTER_API_KEY, OPENROUTER_ENDPOINT, OPENROUTER_MODEL
from typing import Dict, Any, List
import asyncio

_client = None

def get_client():
    global _client
    if _client is None:
        _client = httpx.AsyncClient(timeout=60.0)
    return _client

async def call_openrouter(messages: List[Dict[str, str]], temperature: float = 0.0, max_tokens: int = 800) -> Dict[str, Any]:
    """
    Call openrouter.ai chat completions.
    """
    if not OPENROUTER_API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY not set in environment")

    payload = {
        "model": OPENROUTER_MODEL,
        "messages": messages,
        "temperature": temperature,
        # you can set other params as allowed
    }
    client = get_client()
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    resp = await client.post(OPENROUTER_ENDPOINT, json=payload, headers=headers)
    resp.raise_for_status()
    return resp.json()
