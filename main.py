import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

load_dotenv()

# Create FastAPI application
app = FastAPI(
    title="Task Tracker API",
    description="A simple API to manage tasks",
    version="1.0.0"
)
@app.get("/")
def home():
    return {"app_name": os.getenv("APP_NAME", "Task Tracker")}

# Pydantic model for task validation
class Task(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=100)
    done: bool = False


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
@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return tasks


# Get a single task by its ID
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

# Create a new task
@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):

    # Check for duplicate task ID
    for existing_task in tasks:
        if existing_task["id"] == task.id:
            raise HTTPException(
                status_code=400,
                detail="Task ID already exists"
            )

    # Add new task
    tasks.append(task.model_dump())

    return task
