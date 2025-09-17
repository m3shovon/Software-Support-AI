from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from typing import Union


class ProductBase(BaseModel):
    id: Optional[int]
    title: Optional[str]
    slug: Optional[str]
    product_code: Optional[str]
    quantity: Optional[int]
    min_price: Optional[float]
    max_price: Optional[float]
    # Accept dict or string (normalize later)
    data: Optional[Union[Dict[str, Any], str]] = {}
    # Accept list or string
    locations: Optional[Union[List[Dict[str, Any]], str]] = []

    # Optional: a method to normalize before returning
    def normalize(self):
        # Ensure data is dict
        if not isinstance(self.data, dict):
            self.data = {}
        # Ensure locations is list
        if isinstance(self.locations, str):
            try:
                import json
                self.locations = json.loads(self.locations)
            except:
                self.locations = []
        elif self.locations is None:
            self.locations = []

class ChatRequest(BaseModel):
    query: str
    product_identifier: Optional[str] = None  # slug, barcode, product_code or title fragment
    context_limit: Optional[int] = None

class ChatResponse(BaseModel):
    answer: str
    source_product: Optional[ProductBase] = None
    raw_model_response: Optional[Dict[str, Any]] = None
