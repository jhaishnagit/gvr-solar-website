from ..repositories.gallery_items_repository import GalleryItemsRepository
from .base import BaseService


class GalleryItemsService(BaseService):
    repository = GalleryItemsRepository()
