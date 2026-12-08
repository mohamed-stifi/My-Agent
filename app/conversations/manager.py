from uuid import UUID

from app.conversations.models import (
    Conversation,
    Message,
    MessageRole,
)
from app.conversations.repository import ConversationRepository
from app.sessions.manager import (
    SessionManager,
    SessionNotFoundError,
)
from app.sessions.models import SessionStatus


class ConversationNotFoundError(Exception):
    pass


class InvalidSessionForConversationError(Exception):
    pass


class ConversationManager:

    def __init__(
        self,
        repository: ConversationRepository,
        session_manager: SessionManager,
    ):
        self.repository = repository
        self.session_manager = session_manager

    def create_conversation(self, session_id: UUID) -> Conversation:
        try:
            session = self.session_manager.get_session(session_id)
        except SessionNotFoundError:
            raise InvalidSessionForConversationError(
                "Session does not exist"
            )

        if session.status != SessionStatus.ACTIVE:
            raise InvalidSessionForConversationError(
                "Cannot create a conversation in a closed session"
            )

        conversation = Conversation(session_id=session_id)
        self.repository.save_conversation(conversation)

        return conversation

    def get_conversation(self, conversation_id: UUID) -> Conversation:
        conversation = self.repository.get_conversation(conversation_id)

        if conversation is None:
            raise ConversationNotFoundError(
                "Conversation not found"
            )

        return conversation

    def get_session_conversations(
        self, session_id: UUID
    ) -> list[Conversation]:
        try:
            self.session_manager.get_session(session_id)
        except SessionNotFoundError:
            raise InvalidSessionForConversationError(
                "Session does not exist"
            )

        return self.repository.get_conversations_by_session(session_id)

    def add_message(
        self,
        conversation_id: UUID,
        role: MessageRole,
        content: str,
    ) -> Message:
        self.get_conversation(conversation_id)

        message = Message(
            conversation_id=conversation_id,
            role=role,
            content=content,
        )

        self.repository.save_message(message)
        return message

    def get_history(self, conversation_id: UUID) -> list[Message]:
        self.get_conversation(conversation_id)

        return self.repository.get_messages(conversation_id)
