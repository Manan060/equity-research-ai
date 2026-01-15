from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .db import Base, engine
from .api.report import router as report_router

def create_app() -> FastAPI:
    app = FastAPI(title="Equity Research AI (MVP)")

    # Create DB tables on startup (fine for MVP; later use Alembic migrations)
    Base.metadata.create_all(bind=engine)

    # Allow React dev server to call API
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://localhost:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(report_router)
    return app

app = create_app()
