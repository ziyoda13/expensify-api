from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import User
from app.schemas.auth_schemas import SignUpDto,LoginDto
from fastapi import HTTPException
from app.core.security import hash_password, verify_password,create_access_token


def handle_signup(data: SignUpDto, db: Session):
    user = User(username=data.username, hashed_password=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def handle_login(data: LoginDto, db: Session):
    user = db.execute(select(User).where(User.username == data.username)).scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=401, detail="Username or password is invalid")

    if not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Username or password is invalid")

    return {
        "access_token": create_access_token(user.id)
    }


