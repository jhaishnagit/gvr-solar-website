from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class News(db.Model):
    __tablename__ = 'news_t'
    __table_args__ = {'schema': 'public'}
    news_id = db.Column(BigInteger, Identity(), primary_key=True)
    category_id = db.Column(BigInteger, ForeignKey("public.news_categories_t.category_id"), nullable=True)
    title = db.Column(Text, nullable=False)
    slug = db.Column(String(270), nullable=False)
    summary = db.Column(Text, nullable=True)
    content = db.Column(Text, nullable=True)
    author_id = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    source_url = db.Column(Text, nullable=True)
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    published_at = db.Column(DateTime(timezone=True), nullable=True)
    scheduled_at = db.Column(DateTime(timezone=True), nullable=True)
    is_featured = db.Column(Boolean, nullable=True, server_default=text('false'))
    seo_title = db.Column(Text, nullable=True)
    seo_description = db.Column(Text, nullable=True)
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
