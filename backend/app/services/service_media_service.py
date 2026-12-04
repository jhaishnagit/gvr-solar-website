from ..repositories.service_media_repository import ServiceMediaRepository
from .base import BaseService


class ServiceMediaService(BaseService):
    repository = ServiceMediaRepository()
