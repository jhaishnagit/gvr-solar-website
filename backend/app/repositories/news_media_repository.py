from ..models.news_media_model import NewsMedia
from .base import BaseRepository


class NewsMediaRepository(BaseRepository):
    model = NewsMedia
