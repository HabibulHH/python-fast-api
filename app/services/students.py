import json
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock

from app.schemas.student import StudentCreate, StudentRead

_DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "students.json"
_lock = Lock()


def _load() -> list[dict]:
    if not _DATA_FILE.exists():
        return []
    with _DATA_FILE.open() as f:
        return json.load(f)


def _save(students: list[dict]) -> None:
    _DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with _DATA_FILE.open("w") as f:
        json.dump(students, f, indent=2)


def list_students() -> list[StudentRead]:
    return [StudentRead(**s) for s in _load()]


def create_student(payload: StudentCreate) -> StudentRead:
    with _lock:
        students = _load()
        next_id = max((s["id"] for s in students), default=0) + 1
        record = {
            "id": next_id,
            "name": payload.name,
            "age": payload.age,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        students.append(record)
        _save(students)
        return StudentRead(**record)
