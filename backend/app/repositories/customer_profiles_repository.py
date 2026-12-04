from ..models.customer_profiles_model import CustomerProfiles
from .base import BaseRepository


class CustomerProfilesRepository(BaseRepository):
    model = CustomerProfiles
