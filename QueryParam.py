from fastapi import APIRouter

query_router = APIRouter()


@query_router.get("/users")
def get_user(name: str = None): # optional handling of query parameters
    return {
        "name": name
    }
#url -> http://127.0.0.1:8000/users?name=xyz


# default price for query parameters
@query_router.get("/product")
def get_product(price: float = 500.0): # optional handling of query parameters
    return {
        "price": price
    }
# url -> http://127.0.0.1:8000/product?price=500


@query_router.get("/items")
def get_items(name: str = None, price: int = 0): # optional handling of query parameters
    return {
        "name": name,
        "price": price
    }
# url -> http://127.0.0.1:8000/items?name=duracell&price=21
