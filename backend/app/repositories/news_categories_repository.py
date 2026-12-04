from ..models.news_categories_model import NewsCategories
from .base import BaseRepository


class NewsCategoriesRepository(BaseRepository):
    model = NewsCategories
