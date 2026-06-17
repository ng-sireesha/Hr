from fastapi import APIRouter

from app.services.auth_service import (
    AuthService
)
from app.models.user_model import (
    UserRegister,
    UserLogin
)

from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter()


@router.post("/register")
def register(
    request: UserRegister
):

    AuthService.create_user(
        request.username,
        request.password
    )

    return {
        "message": "User registered successfully"
    }

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):

    valid = AuthService.authenticate_user(
        form_data.username,
        form_data.password
    )

    if not valid:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = AuthService.create_access_token(
        form_data.username
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }