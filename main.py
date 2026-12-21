
from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI(
    title="Task Tracker API",
    description="A simple API to manage tasks",
    version="1.0.0"
)


# Pydantic model for task validation
class Task(BaseModel):
    id: int
    title: str
    done: bool


# Sample task data
tasks = [
    {"id": 1, "title": "Learn Python", "done": True},
    {"id": 2, "title": "Learn FastAPI", "done": False},
    {"id": 3, "title": "Build Task Tracker", "done": False}
]


# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}


# Get all tasks
# response_model validates and documents the response
@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return tasks
