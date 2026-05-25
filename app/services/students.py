from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.student import Student
from app.schemas.student import StudentCreate


def list_students(
    db: Session, limit: int, after_id: Optional[int] = None
) -> tuple[list[Student], bool]:
    """Return up to ``limit`` students ordered by id, plus whether more remain.

    ``after_id`` is the id from a decoded cursor; only rows after it are returned.
    Fetches one extra row to detect a following page without a second query.
    """
    stmt = select(Student).order_by(Student.id)
    if after_id is not None:
        stmt = stmt.where(Student.id > after_id)
    rows = list(db.scalars(stmt.limit(limit + 1)))
    has_more = len(rows) > limit
    return rows[:limit], has_more


def create_student(db: Session, payload: StudentCreate) -> Student:
    student = Student(name=payload.name, age=payload.age)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student
