import asyncio
from uuid import uuid4

from app.events.manager import EventManager
from app.events.memory_repository import InMemoryEventRepository
from app.events.models import EventType


def test_publish_and_get_history():
    async def run():
        manager = EventManager(InMemoryEventRepository())
        execution_id = uuid4()

        event = await manager.publish(
            execution_id,
            EventType.EXECUTION_STARTED,
            {"status": "running"},
        )

        history = manager.get_history(execution_id)

        assert len(history) == 1
        assert history[0].id == event.id
        assert history[0].type == EventType.EXECUTION_STARTED

    asyncio.run(run())


def test_subscriber_receives_event():
    async def run():
        manager = EventManager(InMemoryEventRepository())
        execution_id = uuid4()

        stream = manager.subscribe(execution_id)

        # Start listening before publishing.
        listener = asyncio.create_task(anext(stream))

        await asyncio.sleep(0)

        published = await manager.publish(
            execution_id,
            EventType.TOOL_STARTED,
            {"tool": "search"},
        )

        received = await asyncio.wait_for(listener, timeout=2)

        assert received.id == published.id
        assert received.payload["tool"] == "search"

        await stream.aclose()

    asyncio.run(run())


def test_multiple_subscribers():
    async def run():
        manager = EventManager(InMemoryEventRepository())
        execution_id = uuid4()

        stream1 = manager.subscribe(execution_id)
        stream2 = manager.subscribe(execution_id)

        listener1 = asyncio.create_task(anext(stream1))
        listener2 = asyncio.create_task(anext(stream2))

        await asyncio.sleep(0)

        await manager.publish(
            execution_id,
            EventType.MESSAGE_DELTA,
            {"content": "Hello"},
        )

        event1 = await asyncio.wait_for(listener1, timeout=2)
        event2 = await asyncio.wait_for(listener2, timeout=2)

        assert event1.id == event2.id

        await stream1.aclose()
        await stream2.aclose()

    asyncio.run(run())
