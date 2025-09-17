from fastapi import Header, HTTPException, Depends
from .config import SUPPORTAI_API_KEY

async def require_api_key(x_api_key: str | None = Header(None)):
    if SUPPORTAI_API_KEY and x_api_key != SUPPORTAI_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
    return True
