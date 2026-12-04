from ..repositories.customer_reviews_repository import CustomerReviewsRepository
from .base import BaseService


class CustomerReviewsService(BaseService):
    repository = CustomerReviewsRepository()
