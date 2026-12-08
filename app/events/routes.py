import json
from uuid import UUID

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.dependencies import (
    get_event_manager,
    get_execution_manager,
)
from app.executions.manager import ExecutionNotFoundError


router = APIRouter(prefix="/executions", tags=["Events"])


@router.get("/{execution_id}/events")
async def stream_events(execution_id: UUID):

    try:
        get_execution_manager().get_execution(execution_id)
    except ExecutionNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Execution not found",
        )

    event_manager = get_event_manager()

    async def event_stream():
        async for event in event_manager.subscribe(execution_id):
            data = json.dumps(event.model_dump(mode="json"))

            yield (
                f"id: {event.id}\n"
                f"event: {event.type.value}\n"
                f"data: {data}\n\n"
            )

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        },
    )
