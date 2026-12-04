from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class Products(db.Model):
    __tablename__ = 'products_t'
    __table_args__ = {'schema': 'public'}
    product_id = db.Column(BigInteger, Identity(), primary_key=True)
    category_id = db.Column(BigInteger, ForeignKey("public.product_categories_t.category_id"), nullable=False)
    product_name = db.Column(Text, nullable=False)
    product_code = db.Column(String(50), nullable=False)
    slug = db.Column(String(270), nullable=False)
    short_description = db.Column(Text, nullable=True)
    description = db.Column(Text, nullable=True)
    model_number = db.Column(Text, nullable=True)
    capacity_value = db.Column(Numeric, nullable=True)
    capacity_unit = db.Column(Text, nullable=True)
    specifications = db.Column(JSONB, nullable=False, server_default=text("'{}'"))
    price = db.Column(Numeric(14,2), nullable=True)
    warranty_months = db.Column(Integer, nullable=True)
    is_featured = db.Column(Boolean, nullable=True, server_default=text('false'))
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    is_active = db.Column(Boolean, nullable=False, server_default=text('true'))
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
