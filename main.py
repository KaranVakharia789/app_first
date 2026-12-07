from fastapi import FastAPI
from dynamicRoute import router as dynamic_router


app = FastAPI()
app.include_router(dynamic_router)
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
