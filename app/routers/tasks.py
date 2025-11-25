# app/routers/tasks.py
from fastapi import APIRouter, HTTPException, status, Query, Path, Depends
from typing import List, Optional

from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.services.task_service import create_task, get_task_by_id, list_tasks, update_task, delete_task

router = APIRouter(tags=["tasks"])

@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def api_create_task(payload: TaskCreate):
    new = create_task(payload.dict())
    return new

@router.get("/tasks/{task_id}", response_model=TaskResponse)
def api_get_task(task_id: int = Path(..., gt=0)):
    t = get_task_by_id(task_id)
    if not t:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return t

@router.get("/tasks", response_model=List[TaskResponse])
def api_list_tasks(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    status: Optional[str] = Query(None)
):
    return list_tasks(limit=limit, offset=offset, status=status)

@router.patch("/tasks/{task_id}", response_model=TaskResponse)
def api_update_task(task_id: int = Path(..., gt=0), payload: TaskUpdate = None):
    updated = update_task(task_id, payload.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return updated

@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def api_delete_task(task_id: int = Path(..., gt=0)):
    ok = delete_task(task_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return None
