from ..repositories.roles_repository import RolesRepository
from .base import BaseService


class RolesService(BaseService):
    repository = RolesRepository()
