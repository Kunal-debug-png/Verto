from pydantic import BaseModel
from typing import Optional

class ProductCreate(BaseModel):
    name: str
    description: str
    stock_qty: int
    low_stock_threshold: int = 10

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    low_stock_threshold: Optional[int] = None

class ProductReturn(BaseModel):
    id: int
    name: str
    description: str
    stock_qty: int
    low_stock_threshold: int
    
    class Config:
        from_attributes = True

