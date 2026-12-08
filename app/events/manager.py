import asyncio
from collections.abc import AsyncIterator
from uuid import UUID

from app.events.models import AgentEvent, EventType
from app.events.repository import EventRepository


class EventManager:

    def __init__(self, repository: EventRepository):
        self.repository = repository
        self.subscribers: dict[
            UUID, set[asyncio.Queue[AgentEvent]]
        ] = {}

    async def publish(
        self,
        execution_id: UUID,
        event_type: EventType,
        payload: dict | None = None,
    ) -> AgentEvent:

        event = AgentEvent(
            execution_id=execution_id,
            type=event_type,
            payload=payload or {},
        )

        self.repository.save(event)

        subscribers = self.subscribers.get(execution_id, set())

        for queue in list(subscribers):
            await queue.put(event)

        return event

    def get_history(
        self, execution_id: UUID
    ) -> list[AgentEvent]:
        return self.repository.get_by_execution(execution_id)

    async def subscribe(
        self, execution_id: UUID
    ) -> AsyncIterator[AgentEvent]:

        queue: asyncio.Queue[AgentEvent] = asyncio.Queue()

        self.subscribers.setdefault(execution_id, set()).add(queue)

        try:
            while True:
                event = await queue.get()
                yield event
        finally:
            self.subscribers[execution_id].discard(queue)

            if not self.subscribers[execution_id]:
                del self.subscribers[execution_id]
