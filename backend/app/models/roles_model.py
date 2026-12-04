from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class Roles(db.Model):
    __tablename__ = 'roles_t'
    __table_args__ = {'schema': 'public'}
    role_id = db.Column(BigInteger, Identity(), primary_key=True)
    role_code = db.Column(String(50), nullable=False)
    role_name = db.Column(String(100), nullable=False)
    description = db.Column(Text, nullable=True)
    is_active = db.Column(Boolean, nullable=False, server_default=text('true'))
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
