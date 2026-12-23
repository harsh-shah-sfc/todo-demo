
from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from app.schemas.todo_schema import TodoCreate, TodoUpdate
from app.services import todo_service
from app.controllers import todo_controller

router = APIRouter(prefix="/api/v1/todos", tags=["Todos"])


@router.get("/")
async def get_todos():
    return await todo_controller.get_todos()

@router.get("/{todo_id}")
async def get_todo(todo_id: UUID):
    return await todo_controller.get_todo(todo_id)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_todo(todo: TodoCreate):
    return await todo_controller.create_todo(todo)


@router.patch("/{todo_id}")
async def update_todo(todo_id: UUID, todo: TodoUpdate):
    return await todo_controller.update_todo(todo_id, todo)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(todo_id: UUID):
    return await todo_controller.delete_todo(todo_id)

