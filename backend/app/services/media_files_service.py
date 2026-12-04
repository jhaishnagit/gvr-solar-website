from ..repositories.media_files_repository import MediaFilesRepository
from .base import BaseService


class MediaFilesService(BaseService):
    repository = MediaFilesRepository()
