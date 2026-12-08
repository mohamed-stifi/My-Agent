from typing import Protocol
from uuid import UUID

from app.conversations.models import Conversation, Message


class ConversationRepository(Protocol):

    def save_conversation(self, conversation: Conversation) -> None:
        ...

    def get_conversation(self, conversation_id: UUID) -> Conversation | None:
        ...

    def get_conversations_by_session(
        self, session_id: UUID
    ) -> list[Conversation]:
        ...

    def save_message(self, message: Message) -> None:
        ...

    def get_messages(self, conversation_id: UUID) -> list[Message]:
        ...
