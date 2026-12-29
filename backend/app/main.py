"""FastAPI application entrypoint for BACEN Auditor Prep."""

from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text

from app.database import Base, SessionLocal, engine
from app.routers import dashboard, questions, simulados, subjects
from app.seed import seed_database


def _ensure_schema_columns() -> None:
    """Add new columns to existing SQLite tables idempotently."""
    if engine.dialect.name != "sqlite":
        return
    with engine.begin() as conn:
        cols = {row[1] for row in conn.execute(text("PRAGMA table_info(questions)")).fetchall()}
        if "topic_id" not in cols:
            conn.execute(text("ALTER TABLE questions ADD COLUMN topic_id INTEGER REFERENCES topics(id)"))
        if "topic_tag" not in cols:
            conn.execute(text("ALTER TABLE questions ADD COLUMN topic_tag VARCHAR(200) DEFAULT ''"))
        if "is_real" not in cols:
            conn.execute(text("ALTER TABLE questions ADD COLUMN is_real BOOLEAN DEFAULT 0"))

        sim_cols = {row[1] for row in conn.execute(text("PRAGMA table_info(simulado_sessions)")).fetchall()}
        if "exam_mode" not in sim_cols:
            conn.execute(text("ALTER TABLE simulado_sessions ADD COLUMN exam_mode VARCHAR(40) DEFAULT 'fgv'"))
        if "time_limit_seconds" not in sim_cols:
            conn.execute(text("ALTER TABLE simulado_sessions ADD COLUMN time_limit_seconds INTEGER DEFAULT 0"))


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Initialize database schema and seed initial data on startup."""
    Base.metadata.create_all(bind=engine)
    _ensure_schema_columns()
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="BACEN Auditor Prep API",
    description="Plataforma minimalista de estudos para o concurso BACEN (Auditor TI / FGV)",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard.router)
app.include_router(subjects.router)
app.include_router(questions.router)
app.include_router(simulados.router)


@app.get("/api/health")
def healthcheck():
    """Healthcheck endpoint for Kubernetes probes."""
    return {"status": "ok", "service": "bacen-auditor-prep"}


# Serve built React frontend in production / single-container mode
DIST_DIR = Path(__file__).resolve().parents[2] / "frontend" / "dist"
if DIST_DIR.exists():
    assets_dir = DIST_DIR / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

    @app.get("/{full_path:path}")
    def serve_spa(full_path: str):
        """Serve SPA index.html for client-side routes."""
        candidate = DIST_DIR / full_path
        if full_path and candidate.exists() and candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(DIST_DIR / "index.html")
