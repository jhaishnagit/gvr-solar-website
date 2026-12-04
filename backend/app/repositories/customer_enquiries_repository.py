from ..models.customer_enquiries_model import CustomerEnquiries
from .base import BaseRepository


class CustomerEnquiriesRepository(BaseRepository):
    model = CustomerEnquiries
