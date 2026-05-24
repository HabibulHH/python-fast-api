#!/usr/bin/env bash
set -u

BASE="http://127.0.0.1:8000"

# Pretty-print JSON if `jq` is available, otherwise fall back to python.
pp() {
  if command -v jq >/dev/null 2>&1; then
    jq .
  else
    python3 -m json.tool
  fi
}

section() {
  printf '\n\033[1;36m── %s ──\033[0m\n' "$1"
}

section "health"
curl -s "$BASE/health" | pp

section "list students"
curl -s "$BASE/api/v1/students" | pp

section "create student (Diana, 23)"
curl -s -X POST "$BASE/api/v1/students" \
  -H 'Content-Type: application/json' \
  -d '{"name":"Diana","age":23}' | pp

section "validation error (age must be >= 0)"
curl -s -X POST "$BASE/api/v1/students" \
  -H 'Content-Type: application/json' \
  -d '{"name":"X","age":-1}' | pp

section "missing required field (no age)"
curl -s -X POST "$BASE/api/v1/students" \
  -H 'Content-Type: application/json' \
  -d '{"name":"NoAge"}' | pp
