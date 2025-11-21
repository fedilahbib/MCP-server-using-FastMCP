from pydantic import BaseModel
from typing import Optional
 

class Product(BaseModel):
    id: str
    name: str
    category: str
    price: float
    stock: int
    description: Optional[str] = None