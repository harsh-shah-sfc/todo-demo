import asyncio
import logging

from fastapi import HTTPException, status
from postgrest.exceptions import APIError

from app.schemas.auth_schema import LoginRequest, SignupRequest
from app.security import create_access_token, hash_password, verify_password
from app.services import auth_service

logger = logging.getLogger(__name__)

UNIQUE_VIOLATION = "23505"  # Postgres error code for a duplicate value

# Checked when the email is unknown, so both kinds of failed login take
# about the same time and don't reveal which emails have accounts.
DUMMY_HASH = hash_password("not-a-real-password")


def build_auth_response(user):
    return {
        "access_token": create_access_token(user["id"]),
        "user": user
    }


async def signup(data: SignupRequest):
    try:
        password_hash = await asyncio.to_thread(hash_password, data.password)
        users = await auth_service.create_user(data.email, password_hash)
        return build_auth_response(users[0])

    except Exception as exc:
        if isinstance(exc, APIError) and exc.code == UNIQUE_VIOLATION:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="An account with this email already exists"
            ) from exc

        logger.exception("Failed to sign up")
        raise HTTPException(
            status_code=500,
            detail="Unable to sign up"
        ) from exc


async def login(data: LoginRequest):
    try:
        users = await auth_service.get_user_by_email(data.email)
        user = users[0] if users else None

        password_ok = await asyncio.to_thread(
            verify_password,
            data.password,
            user["password_hash"] if user else DUMMY_HASH
        )

        if user is None or not password_ok:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )

        return build_auth_response(user)

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("Failed to log in")
        raise HTTPException(
            status_code=500,
            detail="Unable to log in"
        ) from exc
