from ..repositories.news_categories_repository import NewsCategoriesRepository
from .base import BaseService


class NewsCategoriesService(BaseService):
    repository = NewsCategoriesRepository()
