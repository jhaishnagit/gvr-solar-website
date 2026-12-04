from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class WebsitePages(db.Model):
    __tablename__ = 'website_pages_t'
    __table_args__ = {'schema': 'public'}
    page_id = db.Column(BigInteger, Identity(), primary_key=True)
    page_code = db.Column(Text, nullable=False)
    page_name = db.Column(Text, nullable=False)
    slug = db.Column(String(270), nullable=False)
    seo_title = db.Column(Text, nullable=True)
    seo_description = db.Column(Text, nullable=True)
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
