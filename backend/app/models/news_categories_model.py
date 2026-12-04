from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class NewsCategories(db.Model):
    __tablename__ = 'news_categories_t'
    __table_args__ = {'schema': 'public'}
    category_id = db.Column(BigInteger, Identity(), primary_key=True)
    category_name = db.Column(Text, nullable=False)
    slug = db.Column(String(270), nullable=False)
    description = db.Column(Text, nullable=True)
    is_active = db.Column(Boolean, nullable=False, server_default=text('true'))
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
