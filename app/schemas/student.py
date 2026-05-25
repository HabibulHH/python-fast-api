from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=0, le=150)


class StudentRead(StudentCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime


class StudentList(BaseModel):
    students: list[StudentRead]
    next_cursor: Optional[str] = None
    has_more: bool = False
