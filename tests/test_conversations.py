import pytest

from app.dependencies import (
    get_session_manager,
    get_conversation_manager,
)
from app.sessions.models import SessionStatus
from app.sessions.manager import SessionNotFoundError
from app.conversations.models import MessageRole
from app.conversations.manager import (
    InvalidSessionForConversationError,
    ConversationNotFoundError,
)


def test_create_conversation():
    session = get_session_manager().create_session()

    conversation = get_conversation_manager().create_conversation(session.id)

    assert conversation.session_id == session.id


def test_add_and_retrieve_messages():
    session = get_session_manager().create_session()
    manager = get_conversation_manager()
    conversation = manager.create_conversation(session.id)

    manager.add_message(
        conversation.id, MessageRole.USER, "Hello"
    )
    manager.add_message(
        conversation.id, MessageRole.ASSISTANT, "Hi!"
    )

    messages = manager.get_history(conversation.id)

    assert len(messages) == 2
    assert messages[0].content == "Hello"
    assert messages[1].content == "Hi!"


def test_reject_nonexistent_session():
    from uuid import uuid4

    with pytest.raises(InvalidSessionForConversationError):
        get_conversation_manager().create_conversation(uuid4())


def test_reject_closed_session():
    session_manager = get_session_manager()
    session = session_manager.create_session()
    session_manager.close_session(session.id)

    with pytest.raises(InvalidSessionForConversationError):
        get_conversation_manager().create_conversation(session.id)


def test_reject_nonexistent_conversation():
    from uuid import uuid4

    with pytest.raises(ConversationNotFoundError):
        get_conversation_manager().get_conversation(uuid4())
