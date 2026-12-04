from ..repositories.services_repository import ServicesRepository
from .base import BaseService


class ServicesService(BaseService):
    repository = ServicesRepository()
