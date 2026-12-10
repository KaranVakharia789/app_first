from fastapi import APIRouter

postRouter = APIRouter()

@postRouter.post("/create_user")

# method 1: POST
def create_user(name: str, email: str, age: int):
    user_data = {
        "name": name,
        "email": email,
        "age": age
    }
    return {
        "message": "User created successfully!",
        "user": user_data
    }
#url -> http://127.0.0.1:8000/create_user?name=kar&email=%40gmail&age=25

# method 2: POST
@postRouter.post("/create_user2")
def create_user2(user_data: dict):
    return {
        "message": "User created successfully!",
        "user": user_data
    }
# url -> http://127.0.0.1:8000/create_user2

#--------------- Pydantic Model -----------------
from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    age: int

@postRouter.post("/create_user3")
def create_user3(user_data: User):
    return {
        "message": "User created successfully!",
        "user": user_data
    }

#===============================Pydantic Model nested type=========================

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class UserWithAddress(BaseModel):
    name: str
    email: str
    age: int
    address: Address

@postRouter.post("/create_user_with_address")
def create_user_with_address(user_data: UserWithAddress):
    return {
        "message": "User with address created successfully!",
        "user": user_data
    }