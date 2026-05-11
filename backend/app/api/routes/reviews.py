from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models import Review, Trade, TradeStatus, User
from app.schemas.review import ReviewCreate, ReviewRead

router = APIRouter(prefix="/reviews", tags=["reviews"])


@router.post("", response_model=ReviewRead, status_code=status.HTTP_201_CREATED)
async def create_review(
    payload: ReviewCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Review:
    trade = await db.get(Trade, payload.trade_id)
    if not trade or trade.status != TradeStatus.completed:
        raise HTTPException(status_code=400, detail="Only completed trades can be reviewed")
    if current_user.id not in [trade.buyer_id, trade.seller_id] or payload.reviewee_id not in [trade.buyer_id, trade.seller_id]:
        raise HTTPException(status_code=403, detail="Review must be between trade participants")
    if payload.reviewee_id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot review yourself")

    review = Review(reviewer_id=current_user.id, **payload.model_dump())
    db.add(review)
    await db.commit()
    await db.refresh(review)
    return review
