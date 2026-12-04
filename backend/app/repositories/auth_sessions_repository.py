from ..models.auth_sessions_model import AuthSessions
from .base import BaseRepository


class AuthSessionsRepository(BaseRepository):
    model = AuthSessions
