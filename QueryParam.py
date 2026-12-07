from fastapi import APIRouter

query_router = APIRouter()

#/user?name=xyz&age=25

@query_router.get("/users")
def get_user(name: str, age: int):
    return {
        "name": name,
        "age": age
    }

#url -> http://127.0.0.1:8000/users?name=xyz&age=30