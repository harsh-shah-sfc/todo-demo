from app.database.supabase_client import get_supabase_client


async def get_all_todos(user_id):
    supabase = get_supabase_client()

    response = await (
        supabase
        .table("todos")
        .select("*")
        .eq("user_id", str(user_id))
        .order("created_at", desc=True)
        .execute()
    )

    return response.data


async def get_todo_by_id(user_id, todo_id):
    supabase = get_supabase_client()

    response = await (
        supabase
        .table("todos")
        .select("*")
        .eq("id", str(todo_id))
        .eq("user_id", str(user_id))
        .execute()
    )

    return response.data


async def create_todo(user_id, todo_data):
    supabase = get_supabase_client()

    response = await (
        supabase
        .table("todos")
        .insert({**todo_data, "user_id": str(user_id)})
        .execute()
    )

    return response.data


async def update_todo(user_id, todo_id, todo_data):
    supabase = get_supabase_client()

    response = await (
        supabase
        .table("todos")
        .update(todo_data)
        .eq("id", str(todo_id))
        .eq("user_id", str(user_id))
        .execute()
    )

    return response.data


async def delete_todo(user_id, todo_id):
    supabase = get_supabase_client()

    response = await (
        supabase
        .table("todos")
        .delete()
        .eq("id", str(todo_id))
        .eq("user_id", str(user_id))
        .execute()
    )

    return response.data
