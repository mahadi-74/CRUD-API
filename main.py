from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from typing import Optional

app = FastAPI(title="Task API", version="1.0")

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(status_code=400, content={"error": "Invalid or missing fields. Title is required."})

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

tasks = [
    {"id": 1, "title": "Buy milk", "done": False},
    {"id": 2, "title": "Read a book", "done": False},
    {"id": 3, "title": "Do laundry", "done": True},
]

@app.get("/")
def read_root():
    """Describes the API."""
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
def health_check():
    """Checks if the API is running."""
    return {"status": "ok"}

@app.get("/tasks")
def get_tasks(done: Optional[bool] = None, search: Optional[str] = None):
    """Lists all tasks. Optionally filter by done status or search by title."""
    result = tasks
    if done is not None:
        result = [t for t in result if t["done"] == done]
    if search is not None:
        result = [t for t in result if search.lower() in t["title"].lower()]
    return result

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    """Retrieves a single task by its ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task_in: TaskCreate):
    """Creates a new task."""
    title = task_in.title.strip()
    if not title:
        raise HTTPException(status_code=400, detail="Title is required and cannot be empty")
    
    new_id = max((t["id"] for t in tasks), default=0) + 1
    new_task = {"id": new_id, "title": title, "done": False}
    tasks.append(new_task)
    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task_in: TaskUpdate):
    """Updates a task's title or done status."""
    if task_in.title is None and task_in.done is None:
        raise HTTPException(status_code=400, detail="Empty body or invalid fields")
    if task_in.title is not None and not task_in.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    
    for task in tasks:
        if task["id"] == task_id:
            if task_in.title is not None:
                task["title"] = task_in.title.strip()
            if task_in.done is not None:
                task["done"] = task_in.done
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    """Deletes a task by its ID."""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[i]
            return
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

@app.get("/stats")
def get_stats():
    """Returns statistics about the tasks."""
    total = len(tasks)
    done_count = sum(1 for t in tasks if t["done"])
    return {"total": total, "done": done_count, "open": total - done_count}

@app.post("/reset", status_code=status.HTTP_200_OK)
def reset_tasks():
    """Restores the initial 3 example tasks."""
    global tasks
    tasks.clear()
    tasks.extend([
        {"id": 1, "title": "Buy milk", "done": False},
        {"id": 2, "title": "Read a book", "done": False},
        {"id": 3, "title": "Do laundry", "done": True},
    ])
    return {"status": "reset successful"}


