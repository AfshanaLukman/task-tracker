
from fastapi import FastAPI
from fastapi.responses import Response

app = FastAPI()

# GET API
@app.get("/")
def home():
    return {"message": "Hello, FastAPI!"}


# Favicon API
@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


# POST API
@app.post("/users")
def create_user(name: str, age: int):
    return {
        "message": "User created successfully",
        "name": name,
        "age": age
    }

from fastapi import FastAPI

app = FastAPI()

# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}


# Tasks endpoint
@app.get("/tasks")
def get_tasks():
    return [
        {
            "id": 1,
            "title": "Learn Python",
            "done": True
        },
        {
            "id": 2,
            "title": "Learn FastAPI",
            "done": False
        },
        {
            "id": 3,
            "title": "Build Task Tracker",
            "done": False
        }
    ]
