from fastapi import APIRouter, Depends
from app.schemas.auth_schemas import SignUpDto, SignupResponse, LoggedInUser, LoginDto, LoginResponse
from app.services import auth_service
from app.dependencies import DBDep

router = APIRouter()


@router.post("/signup", response_model=SignupResponse)
def sign_up(data: SignUpDto, db: DBDep):
    return auth_service.handle_signup(data, db)


@router.post("/login", response_model=LoginResponse)
def login(data: LoginDto, db: DBDep):
    return auth_service.handle_login(data, db)