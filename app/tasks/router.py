from uuid import UUID
from fastapi import APIRouter
from .schemas import TaskStatus
from .service import task_status

router = APIRouter(prefix="/tasks", tags=["Фоновые задачи"])


@router.get("/{task_id}", response_model=TaskStatus)
def status(task_id: UUID):
    return task_status(task_id)
