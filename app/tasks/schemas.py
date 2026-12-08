from pydantic import BaseModel


class TaskStatus(BaseModel):
    status: str
    result: str | None
