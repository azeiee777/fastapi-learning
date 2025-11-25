from fastapi import APIRouter, Path, Query, HTTPException, status
from pydantic import BaseModel

router = APIRouter(prefix="/tasks", tags=["Tasks"])

task = []
task_id = 0

task = []
task_id = 0

@router.post("/")
def store_task(
    title: str = Query(..., min_length=5, max_length=20),
    description: str = Query(..., min_length=10)
):
    global task_id
    task_id += 1

    dic = {
        "id": task_id,
        "title": title,
        "description": description
    }

    task.append(dic)
    return dic

@router.get("/{task_id}")
def get_task_by_id(task_id: int):  # FIX 1
    for t in task:
        if t["id"] == task_id:
            return t

    # FIX 2 + FIX 3
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"No task available for id {task_id}"
    )
