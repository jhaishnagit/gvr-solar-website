from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class Users(db.Model):
    __tablename__ = 'users_t'
    __table_args__ = {'schema': 'public'}
    user_id = db.Column(BigInteger, Identity(), primary_key=True)
    role_id = db.Column(BigInteger, ForeignKey("public.roles_t.role_id"), nullable=False)
    full_name = db.Column(String(150), nullable=False)
    email = db.Column(String(255), nullable=False)
    mobile_number = db.Column(String(20), nullable=False)
    password_hash = db.Column(Text, nullable=False)
    email_verified_at = db.Column(DateTime(timezone=True), nullable=True)
    mobile_verified_at = db.Column(DateTime(timezone=True), nullable=True)
    account_status = db.Column(String(30), nullable=False, server_default=text("'ACTIVE'"))
    failed_login_attempts = db.Column(Integer, nullable=False, server_default=text('0'))
    locked_until = db.Column(DateTime(timezone=True), nullable=True)
    last_login_at = db.Column(DateTime(timezone=True), nullable=True)
    password_changed_at = db.Column(DateTime(timezone=True), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
