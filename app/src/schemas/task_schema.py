from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# 🔹 Base schema for shared fields
class TaskBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=255, description="Title of the task")
    description: Optional[str] = Field(None, max_length=500, description="Optional task description")

# 🔹 Schema for task creation (POST)
class TaskCreate(TaskBase):
    pass

# 🔹 Schema for updating existing task (PUT/PATCH)
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=255)
    description: Optional[str] = Field(None, max_length=500)
    is_completed: Optional[bool] = Field(None, description="Set task as complete/incomplete")

# 🔹 Schema for response serialization (GET)
class TaskOut(TaskBase):
    id: int
    is_completed: bool
    created_at: datetime

    class Config:
        orm_mode = True  # ✅ allows returning SQLAlchemy objects directly