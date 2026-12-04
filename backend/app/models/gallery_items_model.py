from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class GalleryItems(db.Model):
    __tablename__ = 'gallery_items_t'
    __table_args__ = {'schema': 'public'}
    gallery_item_id = db.Column(BigInteger, Identity(), primary_key=True)
    media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=False)
    project_id = db.Column(BigInteger, ForeignKey("public.projects_t.project_id"), nullable=True)
    title = db.Column(Text, nullable=False)
    category = db.Column(Text, nullable=True)
    caption = db.Column(Text, nullable=True)
    display_order = db.Column(Integer, nullable=False, server_default=text('0'))
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
