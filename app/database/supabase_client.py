import os
import logging

from dotenv import load_dotenv
from supabase import AsyncClient, create_async_client

load_dotenv()

logger = logging.getLogger(__name__)

supabase: AsyncClient | None = None


async def initialize_supabase():
    global supabase

    try:
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_SECRET_KEY")

        if not url or not key:
            raise ValueError("Supabase credentials are missing")

        supabase = await create_async_client(url, key)

        logger.info("Supabase client initialized successfully")

    except Exception:
        logger.exception("Failed to initialize Supabase client")
        raise


async def close_supabase():
    global supabase

    if supabase is not None:
        try:
            await supabase.postgrest.aclose()
            await supabase.auth.close()
            logger.info("Supabase client closed successfully")
        except Exception:
            logger.exception("Failed to close Supabase client")
            raise
        finally:
            supabase = None


def get_supabase_client() -> AsyncClient:
    if supabase is None:
        raise RuntimeError("Supabase client is not initialized")

    return supabase