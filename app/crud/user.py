# Chứa logic nghiệp vụ

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.schemas.user import UserCreate

async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none() #Lấy giá trị đầu tiên nếu có hoặc trả về none nếu không có

async def create_user(db:AsyncSession, user: UserCreate):
    fake_hash_password = user.password + "123456abc"
    db_user = User(email = user.email, hash_password = fake_hash_password)
    db.add(db_user)
    await db.commit() #Lưu vào db
    await db.refresh(db_user) # để lấy id vừa sinh
    return db_user

async def increment_login_fail(db:AsyncSession, user: User) -> User:
    current_count = user.access_failed_count or 0
    new_count = current_count + 1

    user.access_failed_count = new_count
    if new_count == 5:
        user.is_lock = True

    await db.commit() #Lưu vào db
    return user

async def reset_access_failed_count(db:AsyncSession, user: User) -> User:
    user.access_failed_count = 0
    await db.commit() #Lưu vào db
    return user
