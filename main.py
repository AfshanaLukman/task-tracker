from fastapi import FastAPI, HTTPException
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
from fastapi import FastAPI, HTTPException

# Get a single task by its ID
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    # Search for the task with the matching ID
    for task in tasks:
        if task["id"] == task_id:
            return task

    # Return 404 if the task does not exist
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

# Get a single task by ID
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):

    # Find the task with the matching ID
    for task in tasks:
        if task["id"] == task_id:
            return task

    # If task ID does not exist, return 404 error
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

# Create a new task
@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):

    # Add the new task to the tasks list
    tasks.append(task.model_dump())

    # Return the newly created task
    return task
