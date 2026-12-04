from ..repositories.product_media_repository import ProductMediaRepository
from .base import BaseService


class ProductMediaService(BaseService):
    repository = ProductMediaRepository()
