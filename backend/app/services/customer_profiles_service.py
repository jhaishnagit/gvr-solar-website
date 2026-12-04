from ..repositories.customer_profiles_repository import CustomerProfilesRepository
from .base import BaseService


class CustomerProfilesService(BaseService):
    repository = CustomerProfilesRepository()
