import asyncio
import getpass
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from sqlalchemy import select

from app.core.database import Base, SessionLocal, engine
from app.core.security import hash_password
from app.models import User, UserRole


def main() -> None:
    asyncio.run(create_admin())


async def create_admin() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    username = input("Admin username: ").strip()
    password = getpass.getpass("Admin password: ")
    nickname = input("Nickname: ").strip() or username

    async with SessionLocal() as db:
        existing = await db.scalar(select(User).where(User.username == username))
        if existing:
            existing.role = UserRole.admin
            existing.hashed_password = hash_password(password)
            existing.nickname = nickname
            print("Existing user promoted to admin.")
        else:
            db.add(
                User(
                    username=username,
                    nickname=nickname,
                    hashed_password=hash_password(password),
                    role=UserRole.admin,
                )
            )
            print("Admin user created.")
        await db.commit()


if __name__ == "__main__":
    main()
