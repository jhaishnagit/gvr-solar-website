from ..models.projects_model import Projects
from .base import BaseRepository


class ProjectsRepository(BaseRepository):
    model = Projects
