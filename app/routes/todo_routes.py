from uuid import UUID

from fastapi import APIRouter, Depends, status

from app.controllers import todo_controller
from app.schemas.todo_schema import TodoCreate, TodoUpdate
from app.security import get_current_user_id

router = APIRouter(prefix="/api/v1/todos", tags=["Todos"])


@router.get("/")
async def get_todos(user_id: UUID = Depends(get_current_user_id)):
    return await todo_controller.get_todos(user_id)


@router.get("/{todo_id}")
async def get_todo(
    todo_id: UUID,
    user_id: UUID = Depends(get_current_user_id)
):
    return await todo_controller.get_todo(user_id, todo_id)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_todo(
    todo: TodoCreate,
    user_id: UUID = Depends(get_current_user_id)
):
    return await todo_controller.create_todo(user_id, todo)


@router.patch("/{todo_id}")
async def update_todo(
    todo_id: UUID,
    todo: TodoUpdate,
    user_id: UUID = Depends(get_current_user_id)
):
    return await todo_controller.update_todo(user_id, todo_id, todo)


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(
    todo_id: UUID,
    user_id: UUID = Depends(get_current_user_id)
):
    return await todo_controller.delete_todo(user_id, todo_id)
