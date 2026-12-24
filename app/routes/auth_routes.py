from fastapi import APIRouter, status

from app.controllers import auth_controller
from app.schemas.auth_schema import AuthResponse, LoginRequest, SignupRequest

router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])


# response_model limits what is sent back, so password_hash never leaves the server.
@router.post(
    "/signup",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED
)
async def signup(data: SignupRequest):
    return await auth_controller.signup(data)


@router.post("/login", response_model=AuthResponse)
async def login(data: LoginRequest):
    return await auth_controller.login(data)
