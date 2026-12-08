from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class EventType(str, Enum):
    EXECUTION_STARTED = "execution.started"
    EXECUTION_COMPLETED = "execution.completed"
    EXECUTION_FAILED = "execution.failed"
    EXECUTION_CANCELLED = "execution.cancelled"

    TOOL_STARTED = "tool.started"
    TOOL_COMPLETED = "tool.completed"

    MESSAGE_DELTA = "message.delta"


class AgentEvent(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    execution_id: UUID
    type: EventType
    payload: dict = Field(default_factory=dict)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
