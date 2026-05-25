from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.pagination import decode_cursor, encode_cursor
from app.db.session import get_db
from app.schemas.student import StudentCreate, StudentList, StudentRead
from app.services import students as student_service

router = APIRouter(prefix="/students", tags=["students"])


@router.get("", response_model=StudentList)
def list_students(
    db: Session = Depends(get_db),
    limit: int = Query(default=20, ge=1, le=100),
    cursor: Optional[str] = Query(default=None),
):
    after_id: Optional[int] = None
    if cursor is not None:
        try:
            after_id = decode_cursor(cursor)
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid cursor") from None

    items, has_more = student_service.list_students(db, limit=limit, after_id=after_id)
    next_cursor = encode_cursor(items[-1].id) if has_more and items else None
    return StudentList(students=items, next_cursor=next_cursor, has_more=has_more)


@router.post("", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    return student_service.create_student(db, payload)
