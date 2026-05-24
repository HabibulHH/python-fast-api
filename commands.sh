lsof -ti:8000 | xargs kill -9
lsof -i :8000          # shows PID using the port
kill -9 <PID>          # replace <PID> with the number from above
uvicorn app.main:app --reload --port 8000

# --- API tests ---

# health
curl -s http://127.0.0.1:8000/health

# list students
curl -s http://127.0.0.1:8000/api/v1/students

# create student
curl -s -X POST http://127.0.0.1:8000/api/v1/students \
  -H 'Content-Type: application/json' \
  -d '{"name":"Diana","age":23}'

# validation error (age must be >= 0)
curl -s -X POST http://127.0.0.1:8000/api/v1/students \
  -H 'Content-Type: application/json' \
  -d '{"name":"X","age":-1}'

# missing required field
curl -s -X POST http://127.0.0.1:8000/api/v1/students \
  -H 'Content-Type: application/json' \
  -d '{"name":"NoAge"}'