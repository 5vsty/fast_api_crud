from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.schemas.token import LoginRequest, TokenResponse
from app.crud import user as crud

router = APIRouter()

@router.post("/users/", response_model = UserResponse)
async def create_user_endpoint(user:UserCreate, db:AsyncSession = Depends(get_db)):
    db_user = await crud.get_user_by_email(db, email = user.email)

    if db_user:
        raise HTTPException(status_code=400, detail="Email already exist.")
    
    return await crud.create_user(db=db, user=user)

@router.post("/login")
async def login(login_credential: LoginRequest, db:AsyncSession = Depends(get_db)):
    db_user = await crud.get_user_by_email(db, email = login_credential.email)

    if not db_user:
        raise HTTPException(status_code=404, detail="Email not found.")
    
    if not db_user.is_active or db_user.is_lock:
        raise HTTPException(status_code=400, detail="User not active or being locked.")
    
    if db_user.hash_password != login_credential.password:
        # Tăng số lần đăng nhập thất bại
        await crud.increment_login_fail(db, db_user)
        raise HTTPException(status_code=400, detail="Password incorrect. Please try again.")
    
    await crud.reset_access_failed_count(db, db_user)
    return {
        "access_token": "OK"
    }