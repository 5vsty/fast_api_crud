from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

# Connection String: postgresql+asyncpg://user:pass@host:port/dbname
DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost:5432/postgres"

# Tạo Engine (Bất đồng bộ)
engine = create_async_engine(DATABASE_URL, echo=True) # echo=True để log câu SQL ra console debug

# Tạo Session Factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Base class cho các Models kế thừa
class Base(DeclarativeBase):
    pass

# Dependency Injection để lấy DB Session trong API
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session