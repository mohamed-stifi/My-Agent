from uuid import UUID

from app.sessions.models import Session


class InMemorySessionRepository:

    def __init__(self):
        self.sessions: dict[UUID, Session] = {}

    def save(self, session: Session) -> None:
        self.sessions[session.id] = session

    def get(self, session_id: UUID) -> Session | None:
        return self.sessions.get(session_id)

