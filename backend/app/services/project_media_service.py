from ..repositories.project_media_repository import ProjectMediaRepository
from .base import BaseService


class ProjectMediaService(BaseService):
    repository = ProjectMediaRepository()
