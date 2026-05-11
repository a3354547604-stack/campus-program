from fastapi import APIRouter, Depends
from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models import Message, User
from app.schemas.message import MessageCreate, MessageRead

router = APIRouter(prefix="/messages", tags=["messages"])


@router.get("", response_model=list[MessageRead])
async def inbox(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)) -> list[Message]:
    stmt = select(Message).where(or_(Message.sender_id == current_user.id, Message.receiver_id == current_user.id))
    result = await db.scalars(stmt.order_by(Message.created_at.desc()))
    return list(result.all())


@router.post("", response_model=MessageRead)
async def send_message(
    payload: MessageCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Message:
    message = Message(sender_id=current_user.id, **payload.model_dump())
    db.add(message)
    await db.commit()
    await db.refresh(message)
    return message
