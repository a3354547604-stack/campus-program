from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import require_admin
from app.core.database import get_db
from app.models import Product, Review, Trade, User

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.get("/stats")
async def stats(db: AsyncSession = Depends(get_db)) -> dict[str, int]:
    return {
        "users": await db.scalar(select(func.count(User.id))) or 0,
        "products": await db.scalar(select(func.count(Product.id))) or 0,
        "trades": await db.scalar(select(func.count(Trade.id))) or 0,
        "reviews": await db.scalar(select(func.count(Review.id))) or 0,
    }


@router.get("/products")
async def products(db: AsyncSession = Depends(get_db)) -> list[dict]:
    result = await db.scalars(select(Product).order_by(Product.created_at.desc()))
    rows = result.all()
    return [
        {
            "id": item.id,
            "title": item.title,
            "price": item.price,
            "category": item.category,
            "status": item.status,
            "seller_id": item.seller_id,
            "created_at": item.created_at,
        }
        for item in rows
    ]
