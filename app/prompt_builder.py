from typing import Optional
from .config import MAX_PRODUCT_CHARACTERS
from .utils import trim_product_text
import json

SYSTEM_PROMPT = """
You are SupportAI for an ERP product catalog. Answer concisely and accurately using ONLY the product information provided.
If the product is not found or data is incomplete, say so and provide next steps (e.g., ask for SKU/slug, or recommend contacting support).
Always include which warehouse/location the availability refers to if available.
Do not invent facts.
"""

def build_prompt(user_query: str, product_json: Optional[dict], context_limit: Optional[int] = None) -> list:
    """Return messages array for OpenRouter chat API."""
    limit = context_limit if context_limit else MAX_PRODUCT_CHARACTERS
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT.strip()}
    ]
    if product_json:
        trimmed = trim_product_text(product_json, limit)
        messages.append({
            "role": "system",
            "content": "Product JSON (use this data as factual source):\n" + trimmed
        })
    # finally the user query
    messages.append({
        "role": "user",
        "content": user_query
    })
    return messages
