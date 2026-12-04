from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class MediaFiles(db.Model):
    __tablename__ = 'media_files_t'
    __table_args__ = {'schema': 'public'}
    media_id = db.Column(BigInteger, Identity(), primary_key=True)
    media_type = db.Column(String(20), nullable=False)
    source_type = db.Column(String(20), nullable=False)
    title = db.Column(Text, nullable=False)
    original_filename = db.Column(Text, nullable=True)
    storage_bucket = db.Column(Text, nullable=True)
    storage_path = db.Column(Text, nullable=True)
    external_url = db.Column(Text, nullable=True)
    thumbnail_media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=True)
    mime_type = db.Column(Text, nullable=True)
    file_size_bytes = db.Column(BigInteger, nullable=True)
    width = db.Column(Integer, nullable=True)
    height = db.Column(Integer, nullable=True)
    duration_seconds = db.Column(Numeric, nullable=True)
    alt_text = db.Column(Text, nullable=True)
    visibility = db.Column(String(20), nullable=False, server_default=text("'PRIVATE'"))
    upload_status = db.Column(String(20), nullable=False, server_default=text("'PENDING'"))
    uploaded_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
