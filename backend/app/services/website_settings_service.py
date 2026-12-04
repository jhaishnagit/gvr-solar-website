from ..repositories.website_settings_repository import WebsiteSettingsRepository
from .base import BaseService


class WebsiteSettingsService(BaseService):
    repository = WebsiteSettingsRepository()
