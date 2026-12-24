from app.database.supabase_client import get_supabase_client


async def get_user_by_email(email):
    supabase = get_supabase_client()

    response = await (
        supabase
        .table("users")
        .select("*")
        .eq("email", email)
        .execute()
    )

    return response.data


async def create_user(email, password_hash):
    supabase = get_supabase_client()

    response = await (
        supabase
        .table("users")
        .insert({"email": email, "password_hash": password_hash})
        .execute()
    )

    return response.data
