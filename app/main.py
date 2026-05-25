from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import router as v1_router
from app.db.session import Base, engine
from app.models import student as _student  # noqa: F401  (register model metadata)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup. Swap for Alembic migrations when schema evolves.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(v1_router, prefix="/api/v1")


@app.get("/health")
async def health():
    return {"status": "ok"}
