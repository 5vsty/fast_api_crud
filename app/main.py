# Entry point của FastAPI
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.endpoints import user
from app.core.database import engine, Base

@asynccontextmanager
async def lifespan(app:FastAPI):
    async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    yield

    await engine.dispose()

app = FastAPI(lifespan=lifespan)

app.include_router(user.router, tags=["Users"])