from ..repositories.products_repository import ProductsRepository
from .base import BaseService


class ProductsService(BaseService):
    repository = ProductsRepository()
