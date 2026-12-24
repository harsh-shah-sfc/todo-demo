import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.supabase_client import (
    initialize_supabase,
    close_supabase
)
from app.routes.auth_routes import router as auth_router
from app.routes.todo_routes import router as todo_router

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await initialize_supabase()

    yield

    await close_supabase()


app = FastAPI(
    title="Todo API",
    description="Backend API for Todo application",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
async def home():
    return {"message": "Todo API is running"}


app.include_router(auth_router)
app.include_router(todo_router)
