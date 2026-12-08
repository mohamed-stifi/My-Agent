from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.sessions.manager import (
    SessionManager,
    SessionNotFoundError,
)
from app.sessions.memory_repository import InMemorySessionRepository

repository = InMemorySessionRepository()
manager = SessionManager(repository)

router = APIRouter(prefix="/sessions", tags=["Sessions"])


@router.post("")
def create_session():
    return manager.create_session()


@router.get("/{session_id}")
def get_session(session_id: UUID):
    try:
        return manager.get_session(session_id)
    except SessionNotFoundError:
        raise HTTPException(status_code=404, detail="Session not found")


@router.delete("/{session_id}")
def close_session(session_id: UUID):
    try:
        return manager.close_session(session_id)
    except SessionNotFoundError:
        raise HTTPException(status_code=404, detail="Session not found")
