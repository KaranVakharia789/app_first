from fastapi import APIRouter

router = APIRouter()


@router.get("/users/{user_id}")
def dynamic_route(user_id: int):
    return {
        "user_id": user_id,
        "username": f"user_{user_id}",
        }