from app.sessions.manager import SessionManager
from app.sessions.memory_repository import InMemorySessionRepository

from app.conversations.manager import ConversationManager
from app.conversations.memory_repository import (
    InMemoryConversationRepository,
)

from app.executions.manager import ExecutionManager
from app.executions.memory_repository import InMemoryExecutionRepository

from app.events.manager import EventManager
from app.events.memory_repository import InMemoryEventRepository

session_repository = InMemorySessionRepository()
session_manager = SessionManager(session_repository)

conversation_repository = InMemoryConversationRepository()

conversation_manager = ConversationManager(
    repository=conversation_repository,
    session_manager=session_manager,
)

execution_repository = InMemoryExecutionRepository()

execution_manager = ExecutionManager(
    repository=execution_repository,
    conversation_manager=conversation_manager,
)

event_repository = InMemoryEventRepository()

event_manager = EventManager(
    repository=event_repository,
)


def get_session_manager() -> SessionManager:
    return session_manager


def get_conversation_manager() -> ConversationManager:
    return conversation_manager


def get_execution_manager() -> ExecutionManager:
    return execution_manager


def get_event_manager() -> EventManager:
    return event_manager
