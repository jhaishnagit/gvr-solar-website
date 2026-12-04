from ..models.customer_addresses_model import CustomerAddresses
from .base import BaseRepository


class CustomerAddressesRepository(BaseRepository):
    model = CustomerAddresses
