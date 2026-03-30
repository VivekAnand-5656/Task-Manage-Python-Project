from fastapi import APIRouter, status, Depends, Request
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.users import controller
from src.users.dtos import UserSchema, UserResponse, LoginSchema, LoginResponse

user_routes = APIRouter(prefix="/user")

@user_routes.get("/")
def welcome():
    return {
        "msg":"Welcome to this Api"
    }

@user_routes.post("/register", response_model=UserResponse , status_code=status.HTTP_201_CREATED)
def register(body:UserSchema,db:Session=Depends(get_db)):
    return controller.register(body,db)

# ------ Login -----
@user_routes.post("/login",response_model=LoginResponse, status_code=status.HTTP_200_OK)
def login(body:LoginSchema,db:Session=Depends(get_db)):
    return controller.login(body,db)

# ======== Authorized ========
@user_routes.get("/is_auth",response_model=UserResponse, status_code=status.HTTP_200_OK)
def is_auth(request:Request, db:Session=Depends(get_db)):
    return controller.is_authorized(request,db)
