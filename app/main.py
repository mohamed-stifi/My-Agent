from fastapi import FastAPI

from app.api.routes import router as health_router

app = FastAPI(
    title="My Agent",
    version="0.1.0",
)

app.include_router(health_router)
