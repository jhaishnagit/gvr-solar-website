from ..models.users_model import Users
from .base import BaseRepository


class UsersRepository(BaseRepository):
    model = Users
