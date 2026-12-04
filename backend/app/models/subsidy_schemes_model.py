from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class SubsidySchemes(db.Model):
    __tablename__ = 'subsidy_schemes_t'
    __table_args__ = {'schema': 'public'}
    scheme_id = db.Column(BigInteger, Identity(), primary_key=True)
    scheme_name = db.Column(Text, nullable=False)
    slug = db.Column(String(270), nullable=False)
    description = db.Column(Text, nullable=True)
    eligibility = db.Column(Text, nullable=True)
    benefits = db.Column(Text, nullable=True)
    application_process = db.Column(Text, nullable=True)
    official_url = db.Column(Text, nullable=True)
    effective_from = db.Column(Date, nullable=True)
    effective_to = db.Column(Date, nullable=True)
    media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=True)
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
