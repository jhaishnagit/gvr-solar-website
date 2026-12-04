from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class WebsiteSections(db.Model):
    __tablename__ = 'website_sections_t'
    __table_args__ = {'schema': 'public'}
    section_id = db.Column(BigInteger, Identity(), primary_key=True)
    page_id = db.Column(BigInteger, ForeignKey("public.website_pages_t.page_id"), nullable=False)
    section_key = db.Column(Text, nullable=False)
    title = db.Column(Text, nullable=True)
    subtitle = db.Column(Text, nullable=True)
    content = db.Column(Text, nullable=True)
    content_data = db.Column(JSONB, nullable=True, server_default=text("'{}'"))
    media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=True)
    button_text = db.Column(Text, nullable=True)
    button_url = db.Column(Text, nullable=True)
    display_order = db.Column(Integer, nullable=False, server_default=text('0'))
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
