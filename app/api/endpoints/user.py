from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.crud import user as crud

router = APIRouter()

@router.post("/users/", response_model = UserResponse)
async def create_user_endpoint(user:UserCreate, db:AsyncSession = Depends(get_db)):
    db_user = await crud.get_user_by_email(db, email = user.email)

    if db_user:
        raise HTTPException(status_code=400, detail="Email already exist")
    
    return await crud.create_user(db=db, user=user)