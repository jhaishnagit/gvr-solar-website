from ..models.customer_reviews_model import CustomerReviews
from .base import BaseRepository


class CustomerReviewsRepository(BaseRepository):
    model = CustomerReviews
