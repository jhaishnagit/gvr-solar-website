from ..models.products_model import Products
from .base import BaseRepository


class ProductsRepository(BaseRepository):
    model = Products
