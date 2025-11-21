
from pydantic import BaseModel
class GetProductInput(BaseModel):
    product_id: str
