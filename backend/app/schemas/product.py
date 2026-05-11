from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models import ProductStatus
from app.schemas.user import UserRead


class ProductBase(BaseModel):
    title: str = Field(min_length=2, max_length=80)
    description: str = Field(min_length=1, max_length=5000)
    price: float = Field(ge=0)
    category: str = Field(min_length=1, max_length=40)
    condition: str = Field(default="good", max_length=30)
    location: str | None = Field(default=None, max_length=80)
    image_urls: list[str] = []


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=80)
    description: str | None = None
    price: float | None = Field(default=None, ge=0)
    category: str | None = None
    condition: str | None = None
    location: str | None = None
    image_urls: list[str] | None = None
    status: ProductStatus | None = None


class ProductRead(ProductBase):
    id: int
    seller_id: int
    status: ProductStatus
    created_at: datetime
    updated_at: datetime
    seller: UserRead | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("image_urls", mode="before")
    @classmethod
    def split_image_urls(cls, value: object) -> list[str]:
        if isinstance(value, str):
            return value.splitlines() if value else []
        return value if isinstance(value, list) else []
