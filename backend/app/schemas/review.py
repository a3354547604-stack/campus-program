from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ReviewCreate(BaseModel):
    trade_id: int
    reviewee_id: int
    rating: int = Field(ge=1, le=5)
    content: str | None = Field(default=None, max_length=1000)


class ReviewRead(BaseModel):
    id: int
    trade_id: int
    reviewer_id: int
    reviewee_id: int
    rating: int
    content: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
