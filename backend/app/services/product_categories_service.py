from ..repositories.product_categories_repository import ProductCategoriesRepository
from .base import BaseService


class ProductCategoriesService(BaseService):
    repository = ProductCategoriesRepository()
