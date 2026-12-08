from typing import Protocol
from uuid import UUID

from app.executions.models import Execution


class ExecutionRepository(Protocol):

    def save(self, execution: Execution) -> None:
        ...

    def get(self, execution_id: UUID) -> Execution | None:
        ...

    def get_by_conversation(
        self, conversation_id: UUID
    ) -> list[Execution]:
        ...
