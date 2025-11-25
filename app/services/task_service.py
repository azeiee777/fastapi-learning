# app/services/task_service.py
from typing import List, Optional, Dict, Any
from app.db import repository

def create_task(data: Dict[str, Any]) -> Dict[str, Any]:
    # business rules, defaults
    payload = {
        "title": data["title"],
        "description": data.get("description"),
        "status": data.get("status", "todo")
    }
    return repository.create_task(payload)

def get_task_by_id(task_id: int) -> Optional[Dict[str, Any]]:
    return repository.get_task(task_id)

def list_tasks(limit: int = 10, offset: int = 0, status: Optional[str] = None) -> List[Dict[str, Any]]:
    return repository.list_tasks(limit=limit, offset=offset, status=status)

def update_task(task_id: int, fields: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    return repository.update_task(task_id, fields)

def delete_task(task_id: int) -> bool:
    return repository.delete_task(task_id)
