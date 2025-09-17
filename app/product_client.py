import httpx
from typing import Optional, List, Dict, Any
from .config import PRODUCT_API_BASE_URL
from .schemas import ProductBase
from .utils import fuzzy_find_product
import asyncio

# Single shared client
_client: Optional[httpx.AsyncClient] = None

def get_client() -> httpx.AsyncClient:
    global _client
    if _client is None:
        _client = httpx.AsyncClient(timeout=20.0)
    return _client

async def fetch_all_products() -> List[Dict[str, Any]]:
    """Fetch list from your Django route. Expects JSON list or paginated result."""
    client = get_client()
    resp = await client.get(PRODUCT_API_BASE_URL)
    resp.raise_for_status()
    data = resp.json()
    # If paginated, adapt:
    if isinstance(data, dict) and "results" in data:
        return data["results"]
    if isinstance(data, list):
        return data
    # otherwise try common keys
    return data.get("items", []) if isinstance(data, dict) else []

async def fetch_product_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    client = get_client()
    # try typical endpoint /api/products/{slug}/ or filtering
    try:
        resp = await client.get(f"{PRODUCT_API_BASE_URL}{slug}/")
        if resp.status_code == 200:
            return resp.json()
    except httpx.HTTPError:
        pass
    # fallback to search
    products = await fetch_all_products()
    return fuzzy_find_product(products, slug)

async def fetch_product_by_code_or_barcode(code: str) -> Optional[Dict[str, Any]]:
    products = await fetch_all_products()
    return fuzzy_find_product(products, code, keys=["product_code", "barcode", "title", "slug"])

async def fetch_product(identifier: Optional[str]) -> Optional[Dict[str, Any]]:
    if not identifier:
        return None
    # heuristics
    p = await fetch_product_by_slug(identifier)
    if p:
        return p
    p = await fetch_product_by_code_or_barcode(identifier)
    return p
