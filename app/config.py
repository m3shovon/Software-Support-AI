import os
from dotenv import load_dotenv

load_dotenv()

# Load from environment variables, or set defaults
FASTAPI_HOST = os.getenv("FASTAPI_HOST", "127.0.0.1")
FASTAPI_PORT = int(os.getenv("FASTAPI_PORT", 8888))
PRODUCT_API_BASE_URL = os.getenv("PRODUCT_API_BASE_URL", "http://127.0.0.1:8000/api/product/ai-product/")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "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")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-oss-20b:free")
OPENROUTER_ENDPOINT = os.getenv("OPENROUTER_ENDPOINT", "https://openrouter.ai/api/v1/chat/completions")
SUPPORTAI_API_KEY = os.getenv("SUPPORTAI_API_KEY", "supersecret123")
MAX_PRODUCT_CHARACTERS = int(os.getenv("MAX_PRODUCT_CHARACTERS", "1800"))
