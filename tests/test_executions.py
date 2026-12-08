import pytest

from app.sessions.manager import SessionManager
from app.sessions.memory_repository import InMemorySessionRepository
from app.conversations.manager import ConversationManager
from app.conversations.memory_repository import (
    InMemoryConversationRepository,
)
from app.executions.manager import (
    ExecutionManager,
    ExecutionNotFoundError,
    InvalidExecutionStateError,
)
from app.executions.memory_repository import InMemoryExecutionRepository
from app.executions.models import ExecutionStatus


@pytest.fixture
def manager():
    session_manager = SessionManager(InMemorySessionRepository())

    conversation_manager = ConversationManager(
        InMemoryConversationRepository(),
        session_manager,
    )

    return ExecutionManager(
        InMemoryExecutionRepository(),
        conversation_manager,
    ), session_manager, conversation_manager


def create_conversation(session_manager, conversation_manager):
    session = session_manager.create_session()
    conversation = conversation_manager.create_conversation(session.id)
    return conversation


def test_start_execution(manager):
    execution_manager, session_manager, conversation_manager = manager

    conversation = create_conversation(
        session_manager, conversation_manager
    )

    execution = execution_manager.start_execution(conversation.id)

    assert execution.status == ExecutionStatus.PENDING
    assert execution.conversation_id == conversation.id


def test_execution_lifecycle(manager):
    execution_manager, session_manager, conversation_manager = manager

    conversation = create_conversation(
        session_manager, conversation_manager
    )

    execution = execution_manager.start_execution(conversation.id)
    execution = execution_manager.mark_running(execution.id)

    assert execution.status == ExecutionStatus.RUNNING

    execution = execution_manager.complete_execution(execution.id)

    assert execution.status == ExecutionStatus.COMPLETED
    assert execution.completed_at is not None


def test_cancel_execution(manager):
    execution_manager, session_manager, conversation_manager = manager

    conversation = create_conversation(
        session_manager, conversation_manager
    )

    execution = execution_manager.start_execution(conversation.id)
    execution = execution_manager.cancel_execution(execution.id)

    assert execution.status == ExecutionStatus.CANCELLED


def test_invalid_transition(manager):
    execution_manager, session_manager, conversation_manager = manager

    conversation = create_conversation(
        session_manager, conversation_manager
    )

    execution = execution_manager.start_execution(conversation.id)

    with pytest.raises(InvalidExecutionStateError):
        execution_manager.complete_execution(execution.id)


def test_nonexistent_execution(manager):
    from uuid import uuid4

    execution_manager, _, _ = manager

    with pytest.raises(ExecutionNotFoundError):
        execution_manager.get_execution(uuid4())
