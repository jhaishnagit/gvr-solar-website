from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class Services(db.Model):
    __tablename__ = 'services_t'
    __table_args__ = {'schema': 'public'}
    service_id = db.Column(BigInteger, Identity(), primary_key=True)
    service_name = db.Column(Text, nullable=False)
    slug = db.Column(String(270), nullable=False)
    short_description = db.Column(Text, nullable=True)
    description = db.Column(Text, nullable=True)
    features = db.Column(JSONB, nullable=True, server_default=text("'[]'"))
    icon = db.Column(Text, nullable=True)
    display_order = db.Column(Integer, nullable=False, server_default=text('0'))
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    is_active = db.Column(Boolean, nullable=False, server_default=text('true'))
    published_at = db.Column(DateTime(timezone=True), nullable=True)
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
