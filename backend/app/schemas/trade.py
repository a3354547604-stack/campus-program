from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models import TradeStatus


class TradeCreate(BaseModel):
    product_id: int
    meet_location: str | None = None


class TradeUpdate(BaseModel):
    status: TradeStatus
    meet_location: str | None = None


class TradeRead(BaseModel):
    id: int
    product_id: int
    buyer_id: int
    seller_id: int
    status: TradeStatus
    meet_location: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
