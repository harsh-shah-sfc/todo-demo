
from app.database import supabase


def get_all_todos():
    response = (
        supabase.table("todos")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )
    return response.data


def get_todo_by_id(todo_id):
    response = (
        supabase.table("todos")
        .select("*")
        .eq("id", str(todo_id))
        .execute()
    )
    return response.data


def create_todo(todo_data):
    response = (
        supabase.table("todos")
        .insert(todo_data)
        .execute()
    )
    return response.data


def update_todo(todo_id, todo_data):
    response = (
        supabase.table("todos")
        .update(todo_data)
        .eq("id", str(todo_id))
        .execute()
    )
    return response.data


def delete_todo(todo_id):
    response = (
        supabase.table("todos")
        .delete()
        .eq("id", str(todo_id))
        .execute()
    )
    return response.data
