# Production-grade FastAPI — Student module

Scope: single Student module. Admin-only access to create and list students.

## Open decisions (resolve before building)

- **Database**: Postgres + async SQLAlchemy (default) / SQLite for dev / Postgres + sync
- **Auth**: Self-issued JWT + bcrypt (default) / static admin API key / external provider (Auth0/Clerk)
- **CRUD scope**: just create + list (default) / also get-by-id / update / delete

## Todos

### Foundation
- [ ] Project layout: `app/{api,core,db,models,schemas,services}`, `tests/`, `.env.example`
- [ ] Update `requirements.txt`: fastapi, uvicorn, sqlalchemy, alembic, asyncpg, pydantic-settings, passlib[bcrypt], python-jose, pytest, pytest-asyncio, httpx, ruff
- [ ] `app/core/config.py` — Settings via pydantic-settings reading `.env` (DB URL, JWT secret, expiry, env name)
- [ ] `app/db/session.py` — async SQLAlchemy engine + session, `get_db` dependency

### Data layer
- [ ] User model: id, email, hashed_password, role enum (admin|user), is_active, timestamps
- [ ] Student model: id, name, age, email, timestamps
- [ ] Initialize Alembic; first migration for users + students tables

### Schemas & security
- [ ] Pydantic schemas: UserCreate/Read, Token, StudentCreate/Read, paginated list response
- [ ] `app/core/security.py` — bcrypt hash/verify, JWT encode/decode
- [ ] Auth dependencies: `get_current_user`, `require_admin` (403 if not admin)

### Routers
- [ ] Auth router: `POST /auth/login` (OAuth2 password flow → JWT). CLI/seed for first admin user
- [ ] Students router: `POST /students` (admin), `GET /students` (admin, paginated) under `/api/v1`

### Cross-cutting
- [ ] Global exception handlers + structured error responses (validation, http, unhandled)
- [ ] Structured logging (JSON in prod) + request ID middleware
- [ ] CORS middleware (origins from settings)
- [ ] Keep `/health`, add `/ready` (DB ping)
- [ ] App factory (`create_app`) in `app/main.py`, mount routers, lifespan for DB

### Quality & ops
- [ ] Tests: pytest fixtures for app + ephemeral DB; cover auth, RBAC (non-admin blocked), create/list students
- [ ] Dockerfile (multi-stage, non-root) + `docker-compose.yml` (api + postgres) for local prod-like run
- [ ] Ruff config + pre-commit hooks; README with run/test/migrate steps
