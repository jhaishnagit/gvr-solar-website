from ..repositories.users_repository import UsersRepository
from .base import BaseService


class UsersService(BaseService):
    repository = UsersRepository()
