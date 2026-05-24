from fastapi import APIRouter, status

from app.schemas.student import StudentCreate, StudentList, StudentRead
from app.services import students as student_service

router = APIRouter(prefix="/students", tags=["students"])


@router.get("", response_model=StudentList)
def list_students():
    items = student_service.list_students()
    return StudentList(students=items, total=len(items))


@router.post("", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate):
    return student_service.create_student(payload)
