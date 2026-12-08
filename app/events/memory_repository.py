from uuid import UUID

from app.events.models import AgentEvent


class InMemoryEventRepository:

    def __init__(self):
        self.events: dict[UUID, list[AgentEvent]] = {}

    def save(self, event: AgentEvent) -> None:
        self.events.setdefault(event.execution_id, []).append(event)

    def get_by_execution(
        self, execution_id: UUID
    ) -> list[AgentEvent]:
        return self.events.get(execution_id, [])
