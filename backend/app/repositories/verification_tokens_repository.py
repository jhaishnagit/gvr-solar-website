from ..models.verification_tokens_model import VerificationTokens
from .base import BaseRepository


class VerificationTokensRepository(BaseRepository):
    model = VerificationTokens
