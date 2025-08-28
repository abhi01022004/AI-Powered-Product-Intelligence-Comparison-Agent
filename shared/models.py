from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, Dict, Any, List

class ProductIn(BaseModel):
    source_url: HttpUrl
    title: Optional[str] = None
    price_cents: Optional[int] = None
    currency: Optional[str] = "USD"
    specs: Optional[Dict[str, Any]] = None

class Product(ProductIn):
    id: int
    canonical_product_id: Optional[str] = None

class ReviewIn(BaseModel):
    product_id: int
    author: Optional[str] = None
    rating: Optional[float] = Field(None, ge=0, le=5)
    body: str

class Review(ReviewIn):
    id: int
    sentiment_label: Optional[str] = None
    sentiment_score: Optional[float] = None

class CompareRequest(BaseModel):
    product_ids: List[int]
