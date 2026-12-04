from ..repositories.verification_tokens_repository import VerificationTokensRepository
from .base import BaseService


class VerificationTokensService(BaseService):
    repository = VerificationTokensRepository()
