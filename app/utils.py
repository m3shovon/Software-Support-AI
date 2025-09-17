from typing import List, Dict, Optional
import difflib
from rapidfuzz import process, fuzz

def fuzzy_find_product(products: List[Dict], query: str, keys=None, threshold=60) -> Optional[Dict]:
    """Return best fuzzy match across specified keys. Uses rapidfuzz if available."""
    if not products:
        return None
    if keys is None:
        keys = ["slug", "product_code", "title"]
    # Build candidate mapping
    candidates = []
    for p in products:
        for k in keys:
            v = p.get(k)
            if v:
                candidates.append((f"{p.get('id','')}__{k}__{v}", v, p))
    if not candidates:
        return None
    # Use rapidfuzz
    names = [c[1] for c in candidates]
    results = process.extract(query, names, scorer=fuzz.WRatio, limit=5)
    # results: list of (name, score, index)
    best = None
    for name, score, idx in results:
        if score >= threshold:
            # find candidate with that name
            for c in candidates:
                if c[1] == name:
                    return c[2]
    # fallback difflib close match
    names_only = names
    m = difflib.get_close_matches(query, names_only, n=1, cutoff=0.6)
    if m:
        for c in candidates:
            if c[1] == m[0]:
                return c[2]
    return None

def trim_product_text(prod_json: dict, char_limit: int):
    import json
    s = json.dumps(prod_json, default=str)
    if len(s) <= char_limit:
        return s
    # cut non-critical fields if available
    for field in ("data", "locations", "description", "Attribute_details"):
        if field in prod_json:
            prod_json[field] = str(prod_json[field])[:max(0, int(char_limit * 0.2))]
    s = json.dumps(prod_json, default=str)
    return s[:char_limit]
