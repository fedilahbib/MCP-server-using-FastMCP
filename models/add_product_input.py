from pydantic import BaseModel
from typing import Optional

# ADD PRODUCT
class AddProductInput(BaseModel):
    name: str
    category: str
    price: float
    stock: int
    description: Optional[str] = None
