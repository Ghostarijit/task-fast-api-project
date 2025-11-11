from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from app.src.core.database import get_db
from app.src.models.task_model import Task
from app.src.schemas.task_schema import TaskCreate, TaskUpdate, TaskOut

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# ✅ Create Task (POST)
@router.post("/", response_model=TaskOut)
def create_task(data: TaskCreate, db: Session = Depends(get_db)):
    """
    Create a new task with validated title and description
    """
    task = Task.create(db, title=data.title, description=data.description)
    return task

# ✅ Get All Tasks (GET)
@router.get("/", response_model=List[TaskOut])
def get_tasks(db: Session = Depends(get_db)):
    """
    Get all tasks
    """
    return Task.get_all(db)

# ✅ Get Task by ID (GET)
@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """
    Get a specific task by ID
    """
    task = Task.get_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# ✅ Update Task (PUT)
@router.put("/{task_id}", response_model=TaskOut)
def update_task(task_id: int, data: TaskUpdate, db: Session = Depends(get_db)):
    """
    Update an existing task (partial update)
    """
    task = Task.update(db, task_id, **data.dict(exclude_unset=True))
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# ✅ Delete Task (DELETE)
@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """
    Delete a task by ID
    """
    deleted = Task.delete(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}