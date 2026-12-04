from ..repositories.website_pages_repository import WebsitePagesRepository
from .base import BaseService


class WebsitePagesService(BaseService):
    repository = WebsitePagesRepository()
