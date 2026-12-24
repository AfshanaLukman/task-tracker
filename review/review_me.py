import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI()

API_KEY = os.getenv("API_KEY")


class Task(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=100)
    done: bool = False


tasks = [Task(id=1, title="Learn Python")]


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


@app.post("/tasks")
def create_task(task: Task):
    for existing_task in tasks:
        if existing_task.id == task.id:
            raise HTTPException(
                status_code=400,
                detail="Task ID already exists"
            )

    tasks.append(task)
    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


@app.get("/summary")
def summary(x_api_key: str = Header(None)):
    if not API_KEY or x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Wrong API key"
        )

    return {"total": len(tasks)}