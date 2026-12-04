from ..repositories.news_repository import NewsRepository
from .base import BaseService


class NewsService(BaseService):
    repository = NewsRepository()
