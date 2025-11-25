# app/db/repository.py
# Simple in-memory repository that mimics async DB API.
from typing import List, Optional, Dict, Any

_TASKS: List[Dict[str, Any]] = []
_ID = 0

def create_task(data: Dict[str, Any]) -> Dict[str, Any]:
    global _ID
    _ID += 1
    record = {"id": _ID, **data}
    _TASKS.append(record)
    return record

def get_task(task_id: int) -> Optional[Dict[str, Any]]:
    for t in _TASKS:
        if t["id"] == task_id:
            return t
    return None

def list_tasks(limit: int = 10, offset: int = 0, status: Optional[str] = None) -> List[Dict[str, Any]]:
    results = _TASKS
    if status:
        results = [r for r in results if r.get("status") == status]
    return results[offset: offset + limit]

def update_task(task_id: int, fields: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    t = get_task(task_id)
    if not t:
        return None
    t.update({k: v for k, v in fields.items() if v is not None})
    return t

def delete_task(task_id: int) -> bool:
    global _TASKS
    before = len(_TASKS)
    _TASKS = [t for t in _TASKS if t["id"] != task_id]
    return len(_TASKS) < before
