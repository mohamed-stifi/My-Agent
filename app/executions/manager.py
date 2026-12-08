from datetime import datetime, timezone
from uuid import UUID

from app.executions.models import Execution, ExecutionStatus
from app.executions.repository import ExecutionRepository
from app.conversations.manager import (
    ConversationManager,
    ConversationNotFoundError,
)


class ExecutionNotFoundError(Exception):
    pass


class InvalidExecutionStateError(Exception):
    pass


class ExecutionManager:

    def __init__(
        self,
        repository: ExecutionRepository,
        conversation_manager: ConversationManager,
    ):
        self.repository = repository
        self.conversation_manager = conversation_manager

    def start_execution(self, conversation_id: UUID) -> Execution:
        conversation = self.conversation_manager.get_conversation(
            conversation_id
        )

        execution = Execution(
            session_id=conversation.session_id,
            conversation_id=conversation.id,
        )

        self.repository.save(execution)
        return execution

    def get_execution(self, execution_id: UUID) -> Execution:
        execution = self.repository.get(execution_id)

        if execution is None:
            raise ExecutionNotFoundError("Execution not found")

        return execution

    def get_conversation_executions(
        self, conversation_id: UUID
    ) -> list[Execution]:
        self.conversation_manager.get_conversation(conversation_id)

        return self.repository.get_by_conversation(conversation_id)

    def mark_running(self, execution_id: UUID) -> Execution:
        execution = self.get_execution(execution_id)

        if execution.status != ExecutionStatus.PENDING:
            raise InvalidExecutionStateError(
                "Only pending executions can start"
            )

        execution = execution.model_copy(update={
            "status": ExecutionStatus.RUNNING,
            "started_at": datetime.now(timezone.utc),
        })

        self.repository.save(execution)
        return execution

    def complete_execution(self, execution_id: UUID) -> Execution:
        execution = self.get_execution(execution_id)

        if execution.status != ExecutionStatus.RUNNING:
            raise InvalidExecutionStateError(
                "Only running executions can complete"
            )

        execution = execution.model_copy(update={
            "status": ExecutionStatus.COMPLETED,
            "completed_at": datetime.now(timezone.utc),
        })

        self.repository.save(execution)
        return execution

    def fail_execution(
        self, execution_id: UUID, error: str
    ) -> Execution:
        execution = self.get_execution(execution_id)

        if execution.status != ExecutionStatus.RUNNING:
            raise InvalidExecutionStateError(
                "Only running executions can fail"
            )

        execution = execution.model_copy(update={
            "status": ExecutionStatus.FAILED,
            "completed_at": datetime.now(timezone.utc),
            "error": error,
        })

        self.repository.save(execution)
        return execution

    def cancel_execution(self, execution_id: UUID) -> Execution:
        execution = self.get_execution(execution_id)

        if execution.status not in {
            ExecutionStatus.PENDING,
            ExecutionStatus.RUNNING,
        }:
            raise InvalidExecutionStateError(
                "Execution cannot be cancelled in its current state"
            )

        execution = execution.model_copy(update={
            "status": ExecutionStatus.CANCELLED,
            "completed_at": datetime.now(timezone.utc),
        })

        self.repository.save(execution)
        return execution
