from fastapi import APIRouter, Depends, HTTPException

from pydantic import BaseModel, EmailStr

from sqlalchemy.orm import Session

from database.database import get_db

from auth.authService import (
    register_user,
    login_user,
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


class RegisterRequest(BaseModel):

    email: EmailStr
    password: str


class LoginRequest(BaseModel):

    email: EmailStr
    password: str


class AuthResponse(BaseModel):

    access_token: str
    token_type: str


@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db),
):

    user = register_user(
        db,
        request.email,
        request.password,
    )

    if user is None:

        raise HTTPException(
            status_code=400,
            detail="Email already registered",
        )

    return {
        "message": "User registered successfully",
        "email": user.email,
    }


@router.post(
    "/login",
    response_model=AuthResponse,
)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):

    token = login_user(
        db,
        request.email,
        request.password,
    )

    if token is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    return {
        "access_token": token,
        "token_type": "bearer",
    }