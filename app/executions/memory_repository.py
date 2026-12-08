from uuid import UUID

from app.executions.models import Execution


class InMemoryExecutionRepository:

    def __init__(self):
        self.executions: dict[UUID, Execution] = {}

    def save(self, execution: Execution) -> None:
        self.executions[execution.id] = execution

    def get(self, execution_id: UUID) -> Execution | None:
        return self.executions.get(execution_id)

    def get_by_conversation(
        self, conversation_id: UUID
    ) -> list[Execution]:
        return sorted(
            [
                execution
                for execution in self.executions.values()
                if execution.conversation_id == conversation_id
            ],
            key=lambda execution: execution.created_at,
        )
