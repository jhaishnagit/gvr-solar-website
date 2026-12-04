from ..repositories.website_sections_repository import WebsiteSectionsRepository
from .base import BaseService


class WebsiteSectionsService(BaseService):
    repository = WebsiteSectionsRepository()
