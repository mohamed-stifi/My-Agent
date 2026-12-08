from typing import Protocol
from uuid import UUID

from app.events.models import AgentEvent


class EventRepository(Protocol):

    def save(self, event: AgentEvent) -> None:
        ...

    def get_by_execution(
        self, execution_id: UUID
    ) -> list[AgentEvent]:
        ...
