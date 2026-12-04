from ..models.news_model import News
from .base import BaseRepository


class NewsRepository(BaseRepository):
    model = News
