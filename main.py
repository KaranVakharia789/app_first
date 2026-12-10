from fastapi import FastAPI
from dynamicRoute import router as dynamic_router
from QueryParam import query_router as get_user
from postAPI import postRouter
from curd import curdApp
from path_query_body import router_query

app = FastAPI()
app.include_router(dynamic_router)
app.include_router(get_user)
app.include_router(postRouter)
app.include_router(curdApp)
app.include_router(router_query)

# Home Route
@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

#About Route
@app.get("/about")
def about():
    return {"Location": "India", "Language": "Python", "Framework": "FastAPI"}

#Info Route
@app.get("/info")
def info():
    return {
        "user": "Karan V",
        "email": "KaranV6668889@gmail.com",
        "Mobile": "1234567890"
        }
