import logging
from uuid import UUID

from fastapi import HTTPException, status

from app.schemas.todo_schema import TodoCreate, TodoUpdate
from app.services import todo_service

logger = logging.getLogger(__name__)


async def get_todos():
    try:
        return await todo_service.get_all_todos()

    except Exception as exc:
        logger.exception("Failed to fetch todos")
        raise HTTPException(
            status_code=500,
            detail="Unable to fetch todos"
        ) from exc


async def get_todo(todo_id: UUID):
    try:
        todos = await todo_service.get_todo_by_id(todo_id)

        if not todos:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )

        return todos[0]

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("Failed to fetch todo")
        raise HTTPException(
            status_code=500,
            detail="Unable to fetch todo"
        ) from exc


async def create_todo(todo: TodoCreate):
    try:
        return (
            await todo_service.create_todo(
                todo.model_dump()
            )
        )[0]

    except Exception as exc:
        logger.exception("Failed to create todo")
        raise HTTPException(
            status_code=500,
            detail="Unable to create todo"
        ) from exc


async def update_todo(todo_id: UUID, todo: TodoUpdate):
    try:
        update_data = todo.model_dump(exclude_unset=True)

        if not update_data:
            raise HTTPException(
                status_code=400,
                detail="No fields provided for update"
            )

        updated = await todo_service.update_todo(
            todo_id,
            update_data
        )

        if not updated:
            raise HTTPException(
                status_code=404,
                detail="Todo not found"
            )

        return updated[0]

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("Failed to update todo")
        raise HTTPException(
            status_code=500,
            detail="Unable to update todo"
        ) from exc


async def delete_todo(todo_id: UUID):
    try:
        deleted = await todo_service.delete_todo(todo_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Todo not found"
            )

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("Failed to delete todo")
        raise HTTPException(
            status_code=500,
            detail="Unable to delete todo"
        ) from exc