from ..models.product_categories_model import ProductCategories
from .base import BaseRepository


class ProductCategoriesRepository(BaseRepository):
    model = ProductCategories
