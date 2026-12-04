from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class ProjectMedia(db.Model):
    __tablename__ = 'project_media_t'
    __table_args__ = {'schema': 'public'}
    project_media_id = db.Column(BigInteger, Identity(), primary_key=True)
    project_id = db.Column(BigInteger, ForeignKey("public.projects_t.project_id"), nullable=False)
    media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=False)
    is_primary = db.Column(Boolean, nullable=False, server_default=text('false'))
    display_order = db.Column(Integer, nullable=False, server_default=text('0'))
    media_stage = db.Column(Text, nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
