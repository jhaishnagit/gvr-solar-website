from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class ProductCategories(db.Model):
    __tablename__ = 'product_categories_t'
    __table_args__ = {'schema': 'public'}
    category_id = db.Column(BigInteger, Identity(), primary_key=True)
    parent_category_id = db.Column(BigInteger, ForeignKey("public.product_categories_t.category_id"), nullable=True)
    category_name = db.Column(Text, nullable=False)
    slug = db.Column(String(270), nullable=False)
    description = db.Column(Text, nullable=True)
    media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=True)
    display_order = db.Column(Integer, nullable=False, server_default=text('0'))
    is_active = db.Column(Boolean, nullable=False, server_default=text('true'))
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
