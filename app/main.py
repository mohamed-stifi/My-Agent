from fastapi import FastAPI

from app.api.routes import router as health_router
from app.sessions.routes import router as session_router

app = FastAPI(
    title="My Agent",
    version="0.1.0",
)

app.include_router(health_router)
app.include_router(session_router)
