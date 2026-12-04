from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class ProductMedia(db.Model):
    __tablename__ = 'product_media_t'
    __table_args__ = {'schema': 'public'}
    product_media_id = db.Column(BigInteger, Identity(), primary_key=True)
    product_id = db.Column(BigInteger, ForeignKey("public.products_t.product_id"), nullable=False)
    media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=False)
    is_primary = db.Column(Boolean, nullable=False, server_default=text('false'))
    display_order = db.Column(Integer, nullable=False, server_default=text('0'))
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
