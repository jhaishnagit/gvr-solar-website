from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class VerificationTokens(db.Model):
    __tablename__ = 'verification_tokens_t'
    __table_args__ = {'schema': 'public'}
    token_id = db.Column(BigInteger, Identity(), primary_key=True)
    user_id = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=False)
    destination = db.Column(Text, nullable=False)
    token_hash = db.Column(Text, nullable=False)
    purpose = db.Column(String(40), nullable=False)
    expires_at = db.Column(DateTime(timezone=True), nullable=False)
    consumed_at = db.Column(DateTime(timezone=True), nullable=True)
    attempt_count = db.Column(Integer, nullable=False, server_default=text('0'))
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
