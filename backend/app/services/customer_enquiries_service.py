from ..repositories.customer_enquiries_repository import CustomerEnquiriesRepository
from .base import BaseService


class CustomerEnquiriesService(BaseService):
    repository = CustomerEnquiriesRepository()
