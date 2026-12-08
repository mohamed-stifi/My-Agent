from fastapi import FastAPI

from app.api.routes import router as health_router
from app.sessions.routes import router as session_router
from app.conversations.routes import router as conversation_router
from app.executions.routes import router as execution_router
from app.events.routes import router as event_router

app = FastAPI(
    title="My Agent",
    version="0.1.0",
)

app.include_router(health_router)
app.include_router(session_router)
app.include_router(conversation_router)
app.include_router(execution_router)
app.include_router(event_router)
