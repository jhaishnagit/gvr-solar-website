from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class AuthSessions(db.Model):
    __tablename__ = 'auth_sessions_t'
    __table_args__ = {'schema': 'public'}
    session_id = db.Column(BigInteger, Identity(), primary_key=True)
    user_id = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=False)
    refresh_token_hash = db.Column(Text, nullable=False)
    ip_address = db.Column(INET, nullable=True)
    user_agent = db.Column(Text, nullable=True)
    expires_at = db.Column(DateTime(timezone=True), nullable=False)
    revoked_at = db.Column(DateTime(timezone=True), nullable=True)
    last_used_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
