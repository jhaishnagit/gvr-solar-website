from ..repositories.enquiry_status_history_repository import EnquiryStatusHistoryRepository
from .base import BaseService


class EnquiryStatusHistoryService(BaseService):
    repository = EnquiryStatusHistoryRepository()
