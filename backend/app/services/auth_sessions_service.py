from ..repositories.auth_sessions_repository import AuthSessionsRepository
from .base import BaseService


class AuthSessionsService(BaseService):
    repository = AuthSessionsRepository()
