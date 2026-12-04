from ..repositories.customer_addresses_repository import CustomerAddressesRepository
from .base import BaseService


class CustomerAddressesService(BaseService):
    repository = CustomerAddressesRepository()
