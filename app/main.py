from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .schemas import ChatRequest, ChatResponse, ProductBase
from .product_client import fetch_product, fetch_all_products
from .prompt_builder import build_prompt
from .openrouter_client import call_openrouter
from .api_key_auth import require_api_key
import uvicorn
from .config import FASTAPI_HOST, FASTAPI_PORT

app = FastAPI(title="SupportAI for Products")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/support/chat", response_model=ChatResponse)
async def support_chat(req: ChatRequest, authorized: bool = Depends(require_api_key)):
    # 1) Try to locate product if product_identifier supplied
    product_json = None
    if req.product_identifier:
        product_json = await fetch_product(req.product_identifier)

    # 2) If not found, optionally fallback to scanning list and fuzzy match
    if not product_json and req.product_identifier:
        # fetch_all_products and fuzzy search could be used; product_client.fetch_product does that
        pass

    # 3) Build prompt and call model
    messages = build_prompt(req.query, product_json, context_limit=req.context_limit)
    try:
        model_resp = await call_openrouter(messages)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"AI model error: {e}")
    # Parse model text: depends on response format from openrouter (which proxies OpenAI style)
    # common response shape: {choices: [{message: {content: "..."}}, ...], ...}
    answer_text = ""
    try:
        choices = model_resp.get("choices", [])
        if choices:
            # support both ChatCompletions style and other variants
            message = choices[0].get("message") or {}
            answer_text = message.get("content") or choices[0].get("text") or ""
        else:
            answer_text = model_resp.get("text", "")
    except Exception:
        answer_text = str(model_resp)

    # Return
    response_obj = {
        "answer": answer_text.strip(),
        "source_product": product_json,
        "raw_model_response": model_resp
    }
    return response_obj

@app.get("/support/product/{identifier}", response_model=ProductBase)
async def get_product(identifier: str, authorized: bool = Depends(require_api_key)):
    p = await fetch_product(identifier)
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    return p

if __name__ == "__main__":
    uvicorn.run("app.main:app", host=FASTAPI_HOST, port=int(FASTAPI_PORT), reload=True)
