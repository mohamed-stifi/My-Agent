from app.sessions.manager import SessionManager
from app.sessions.memory_repository import InMemorySessionRepository
from app.sessions.models import SessionStatus


def test_create_session():
    manager = SessionManager(InMemorySessionRepository())

    session = manager.create_session()

    assert session.id is not None
    assert session.status == SessionStatus.ACTIVE


def test_get_session():
    manager = SessionManager(InMemorySessionRepository())

    created = manager.create_session()
    retrieved = manager.get_session(created.id)

    assert retrieved.id == created.id


def test_close_session():
    manager = SessionManager(InMemorySessionRepository())

    session = manager.create_session()
    closed = manager.close_session(session.id)

    assert closed.status == SessionStatus.CLOSED
