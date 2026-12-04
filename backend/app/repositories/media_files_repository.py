from ..models.media_files_model import MediaFiles
from .base import BaseRepository


class MediaFilesRepository(BaseRepository):
    model = MediaFiles
