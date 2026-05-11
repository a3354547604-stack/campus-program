from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class MessageCreate(BaseModel):
    receiver_id: int
    product_id: int | None = None
    content: str = Field(min_length=1, max_length=2000)


class MessageRead(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    product_id: int | None
    content: str
    is_read: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
