# python-fast-api

A small [FastAPI](https://fastapi.tiangolo.com/) REST API for managing students. Records are persisted to a JSON file on disk ([data/students.json](data/students.json)), with thread-safe writes.

## Requirements

- Python 3.10+ (uses `list[...]` / `X | Y` typing)
- Dependencies listed in [requirements.txt](requirements.txt)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running

```bash
uvicorn app.main:app --reload --port 8000
```

The API is then available at `http://127.0.0.1:8000`. Interactive docs are served at `http://127.0.0.1:8000/docs`.

## Endpoints

| Method | Path                | Description                       |
| ------ | ------------------- | --------------------------------- |
| GET    | `/health`           | Health check (`{"status": "ok"}`) |
| GET    | `/api/v1/students`  | List all students                 |
| POST   | `/api/v1/students`  | Create a student                  |

### Create a student

```bash
curl -s -X POST http://127.0.0.1:8000/api/v1/students \
  -H 'Content-Type: application/json' \
  -d '{"name":"Diana","age":23}'
```

Validation rules (see [app/schemas/student.py](app/schemas/student.py)):

- `name` — required, 1–100 characters
- `age` — required, integer between 0 and 150

Invalid payloads return a `422` with details.

## Testing

Run the test suite with [pytest](https://docs.pytest.org/):

```bash
pytest
```

Or exercise a running server end-to-end with the included script:

```bash
./test.sh
```

## Project structure

```
app/
  main.py            # FastAPI app + /health
  api/v1/            # Versioned routers (students)
  schemas/           # Pydantic request/response models
  services/          # Business logic + JSON file persistence
data/students.json   # Persisted student records
tests/               # pytest tests
test.sh              # Curl-based smoke test against a running server
```
