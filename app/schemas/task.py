# app/schemas/task.py
from pydantic import BaseModel, Field
from typing import Optional

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=5, max_length=100)
    description: Optional[str] = Field(None, min_length=0, max_length=200)

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=5, max_length=100)
    description: Optional[str] = Field(None, min_length=0, max_length=200)
    status: Optional[str] = Field(None)  # later validate enum

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]

    class Config:
        orm_mode = True
