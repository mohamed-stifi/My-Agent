from uuid import UUID

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.conversations.manager import (
    ConversationManager,
    ConversationNotFoundError,
    InvalidSessionForConversationError,
)
from app.conversations.models import MessageRole


router = APIRouter(prefix="/conversations", tags=["Conversations"])


def get_manager() -> ConversationManager:
    from app.dependencies import get_conversation_manager
    return get_conversation_manager()


class CreateMessageRequest(BaseModel):
    role: MessageRole
    content: str


@router.post("/sessions/{session_id}")
def create_conversation(session_id: UUID):
    try:
        return get_manager().create_conversation(session_id)
    except InvalidSessionForConversationError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.get("/{conversation_id}")
def get_conversation(conversation_id: UUID):
    try:
        return get_manager().get_conversation(conversation_id)
    except ConversationNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/{conversation_id}/messages")
def get_messages(conversation_id: UUID):
    try:
        return get_manager().get_history(conversation_id)
    except ConversationNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("/{conversation_id}/messages")
def add_message(conversation_id: UUID, request: CreateMessageRequest):
    try:
        return get_manager().add_message(
            conversation_id,
            request.role,
            request.content,
        )
    except ConversationNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))
