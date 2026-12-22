
from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from app.schemas.todo import TodoCreate, TodoUpdate
from app.services import todo_service

router = APIRouter(prefix="/api/v1/todos", tags=["Todos"])


@router.get("/")
def get_todos():
    return todo_service.get_all_todos()


@router.get("/{todo_id}")
def get_todo(todo_id: UUID):
    todos = todo_service.get_todo_by_id(todo_id)

    if not todos:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todos[0]


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    return todo_service.create_todo(
        todo.model_dump()
    )


@router.patch("/{todo_id}")
def update_todo(todo_id: UUID, todo: TodoUpdate):
    update_data = todo.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    updated = todo_service.update_todo(
        todo_id,
        update_data
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return updated[0]


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: UUID):
    deleted = todo_service.delete_todo(todo_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return None
