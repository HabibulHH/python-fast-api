from fastapi import APIRouter

from app.api.v1 import students

router = APIRouter()
router.include_router(students.router)
