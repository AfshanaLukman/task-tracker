
# review_me.py - written by an AI assistant. Find the problems.

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

API_KEY = "sk-test-12345-do-not-share"


class Task(BaseModel):
    id: int
    title: str
    done: bool = False


tasks = [Task(id=1, title="Learn Python")]


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    return {"error": "Task not found"}


@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
    return {"message": "Task deleted"}


@app.get("/summary")
def summary(key: str):
    if key == API_KEY:
        return {"total": len(tasks)}
    return {"error": "Wrong key"}
