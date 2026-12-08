from uuid import UUID

from app.conversations.models import Conversation, Message


class InMemoryConversationRepository:

    def __init__(self):
        self.conversations: dict[UUID, Conversation] = {}
        self.messages: dict[UUID, list[Message]] = {}

    def save_conversation(self, conversation: Conversation) -> None:
        self.conversations[conversation.id] = conversation
        self.messages.setdefault(conversation.id, [])

    def get_conversation(self, conversation_id: UUID) -> Conversation | None:
        return self.conversations.get(conversation_id)

    def get_conversations_by_session(
        self, session_id: UUID
    ) -> list[Conversation]:
        return [
            conversation
            for conversation in self.conversations.values()
            if conversation.session_id == session_id
        ]

    def save_message(self, message: Message) -> None:
        self.messages.setdefault(message.conversation_id, []).append(message)

    def get_messages(self, conversation_id: UUID) -> list[Message]:
        return sorted(
            self.messages.get(conversation_id, []),
            key=lambda message: message.created_at,
        )
