from pydantic import BaseModel, ConfigDict
from datetime import datetime


class OrderItemDTO(BaseModel):
    order_id: int
    product_id: int
    amount: int


class ResponseOrderItemDTO(OrderItemDTO):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
