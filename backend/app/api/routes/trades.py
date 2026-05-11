from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models import Product, ProductStatus, Trade, TradeStatus, User
from app.schemas.trade import TradeCreate, TradeRead, TradeUpdate

router = APIRouter(prefix="/trades", tags=["trades"])


@router.get("", response_model=list[TradeRead])
async def list_trades(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> list[Trade]:
    stmt = select(Trade).where(or_(Trade.buyer_id == current_user.id, Trade.seller_id == current_user.id))
    result = await db.scalars(stmt.order_by(Trade.created_at.desc()))
    return list(result.all())


@router.post("", response_model=TradeRead, status_code=status.HTTP_201_CREATED)
async def create_trade(
    payload: TradeCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Trade:
    product = await db.get(Product, payload.product_id)
    if not product or product.status != ProductStatus.on_sale:
        raise HTTPException(status_code=404, detail="Available product not found")
    if product.seller_id == current_user.id:
        raise HTTPException(status_code=400, detail="Seller cannot buy own product")

    trade = Trade(
        product_id=product.id,
        buyer_id=current_user.id,
        seller_id=product.seller_id,
        meet_location=payload.meet_location,
    )
    product.status = ProductStatus.reserved
    db.add(trade)
    await db.commit()
    await db.refresh(trade)
    return trade


@router.patch("/{trade_id}", response_model=TradeRead)
async def update_trade(
    trade_id: int,
    payload: TradeUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Trade:
    trade = await db.get(Trade, trade_id)
    if not trade:
        raise HTTPException(status_code=404, detail="Trade not found")
    if current_user.id not in [trade.buyer_id, trade.seller_id]:
        raise HTTPException(status_code=403, detail="Only trade participants can update it")

    trade.status = payload.status
    if payload.meet_location is not None:
        trade.meet_location = payload.meet_location

    product = await db.get(Product, trade.product_id)
    if product and payload.status == TradeStatus.completed:
        product.status = ProductStatus.sold
    if product and payload.status == TradeStatus.cancelled:
        product.status = ProductStatus.on_sale

    await db.commit()
    await db.refresh(trade)
    return trade
