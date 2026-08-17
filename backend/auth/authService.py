from sqlalchemy.orm import Session

from models.user import User

from auth.authUtils import (
    hash_password,
    verify_password,
    create_access_token,
)


def register_user(
    db: Session,
    email: str,
    password: str,
):

    existing_user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if existing_user:
        return None

    user = User(
        email=email,
        hashed_password=hash_password(
            password
        ),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def authenticate_user(
    db: Session,
    email: str,
    password: str,
):

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user:
        return None

    if not verify_password(
        password,
        user.hashed_password,
    ):
        return None

    return user


def login_user(
    db: Session,
    email: str,
    password: str,
):

    user = authenticate_user(
        db,
        email,
        password,
    )

    if not user:
        return None

    token = create_access_token(
        user.email
    )

    return token