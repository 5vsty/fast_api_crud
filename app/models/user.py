# Chứa Class Validate (Pydantic)
from sqlalchemy import String, Integer, Column
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    hash_password: Mapped[str] = mapped_column(String)
    is_active: Mapped[bool] = mapped_column(default = True)
    is_lock: Mapped[bool] = mapped_column(default = False)
    access_failed_count: Mapped[int] = mapped_column(default=0)
    
