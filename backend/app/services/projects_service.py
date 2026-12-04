from ..repositories.projects_repository import ProjectsRepository
from .base import BaseService


class ProjectsService(BaseService):
    repository = ProjectsRepository()
