from app.sessions.manager import SessionManager
from app.sessions.memory_repository import InMemorySessionRepository

from app.conversations.manager import ConversationManager
from app.conversations.memory_repository import (
    InMemoryConversationRepository,
)

session_repository = InMemorySessionRepository()
session_manager = SessionManager(session_repository)

conversation_repository = InMemoryConversationRepository()

conversation_manager = ConversationManager(
    repository=conversation_repository,
    session_manager=session_manager,
)


def get_session_manager() -> SessionManager:
    return session_manager


def get_conversation_manager() -> ConversationManager:
    return conversation_manager
