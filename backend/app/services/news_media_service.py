from ..repositories.news_media_repository import NewsMediaRepository
from .base import BaseService


class NewsMediaService(BaseService):
    repository = NewsMediaRepository()
