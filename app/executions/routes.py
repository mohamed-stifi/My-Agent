from uuid import UUID

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.dependencies import get_execution_manager
from app.executions.manager import (
    ExecutionNotFoundError,
    InvalidExecutionStateError,
)
from app.conversations.manager import ConversationNotFoundError


router = APIRouter(prefix="/executions", tags=["Executions"])


class StartExecutionRequest(BaseModel):
    conversation_id: UUID


@router.post("")
def start_execution(request: StartExecutionRequest):
    try:
        return get_execution_manager().start_execution(
            request.conversation_id
        )
    except ConversationNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/{execution_id}")
def get_execution(execution_id: UUID):
    try:
        return get_execution_manager().get_execution(execution_id)
    except ExecutionNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/conversation/{conversation_id}")
def get_conversation_executions(conversation_id: UUID):
    try:
        return get_execution_manager().get_conversation_executions(
            conversation_id
        )
    except ConversationNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("/{execution_id}/cancel")
def cancel_execution(execution_id: UUID):
    try:
        return get_execution_manager().cancel_execution(execution_id)
    except ExecutionNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except InvalidExecutionStateError as error:
        raise HTTPException(status_code=409, detail=str(error))
