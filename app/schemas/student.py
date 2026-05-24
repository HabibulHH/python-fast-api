from datetime import datetime

from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=0, le=150)


class StudentRead(StudentCreate):
    id: int
    created_at: datetime


class StudentList(BaseModel):
    students: list[StudentRead]
    total: int
