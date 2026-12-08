from typing import Protocol
from uuid import UUID

from app.sessions.models import Session


class SessionRepository(Protocol):

    def save(self, session: Session) -> None:
        ...

    def get(self, session_id: UUID) -> Session | None:
        ...

