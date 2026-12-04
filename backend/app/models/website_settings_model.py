from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class WebsiteSettings(db.Model):
    __tablename__ = 'website_settings_t'
    __table_args__ = {'schema': 'public'}
    setting_id = db.Column(BigInteger, Identity(), primary_key=True)
    setting_key = db.Column(Text, nullable=False)
    setting_value = db.Column(JSONB, nullable=False)
    description = db.Column(Text, nullable=True)
    is_public = db.Column(Boolean, nullable=False, server_default=text('false'))
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
