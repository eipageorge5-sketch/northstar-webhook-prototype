from pydantic import BaseModel


class InventoryUpdate(BaseModel):
    event: str
    product_id: str
    product: str
    quantity: int