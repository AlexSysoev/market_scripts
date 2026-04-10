from fastapi import FastAPI
from app.routers import auth, users
from app.db.database import engine, Base
import app.models as models
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield    

app = FastAPI(lifespan=lifespan, title="Маркетплейсы", version="1.0.0")

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI JWT Auth API"}