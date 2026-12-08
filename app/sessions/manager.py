from datetime import datetime, timezone
from uuid import UUID

from app.sessions.models import Session, SessionStatus
from app.sessions.repository import SessionRepository


class SessionNotFoundError(Exception):
    pass


class SessionManager:

    def __init__(self, repository: SessionRepository):
        self.repository = repository

    def create_session(self) -> Session:
        session = Session()
        self.repository.save(session)
        return session

    def get_session(self, session_id: UUID) -> Session:
        session = self.repository.get(session_id)

        if session is None:
            raise SessionNotFoundError()

        return session

    def close_session(self, session_id: UUID) -> Session:
        session = self.get_session(session_id)

        session = session.model_copy(update={
            "status": SessionStatus.CLOSED,
            "updated_at": datetime.now(timezone.utc),
        })

        self.repository.save(session)
        return session

