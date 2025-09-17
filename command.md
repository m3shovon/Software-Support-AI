# For .env
```
# .env.example
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000

# The Django REST route root for products (must return JSON)
PRODUCT_API_BASE_URL=http://127.0.0.1:8000/api/product/ai-product/

# OpenRouter
OPENROUTER_API_KEY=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
OPENROUTER_MODEL=openai/gpt-oss-20b:free
OPENROUTER_ENDPOINT=https://openrouter.ai/api/v1/chat/completions

# Security
SUPPORTAI_API_KEY=supersecret123

```



# uvicorn app.main:app --reload --port 8888

# http://127.0.0.1:8888/docs