
from fastapi import FastAPI
from app.routes.todos import router as todos_router

app = FastAPI(
    title="Todo API",
    description="Backend API for Todo application",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Todo API is running"}


app.include_router(todos_router)
