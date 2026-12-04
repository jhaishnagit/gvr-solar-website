from ..models.website_settings_model import WebsiteSettings
from .base import BaseRepository


class WebsiteSettingsRepository(BaseRepository):
    model = WebsiteSettings
