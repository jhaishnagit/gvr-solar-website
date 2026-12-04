from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class CustomerProfiles(db.Model):
    __tablename__ = 'customer_profiles_t'
    __table_args__ = {'schema': 'public'}
    customer_id = db.Column(BigInteger, Identity(), primary_key=True)
    user_id = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    customer_code = db.Column(String(50), nullable=False)
    customer_type = db.Column(String(30), nullable=True)
    customer_name = db.Column(String(150), nullable=False)
    business_name = db.Column(Text, nullable=True)
    contact_email = db.Column(Text, nullable=True)
    contact_mobile = db.Column(String(20), nullable=False)
    alternate_mobile = db.Column(String(20), nullable=True)
    profile_media_id = db.Column(BigInteger, ForeignKey("public.media_files_t.media_id"), nullable=True)
    customer_status = db.Column(String(20), nullable=True, server_default=text("'ACTIVE'"))
    preferred_contact_method = db.Column(String(20), nullable=True)
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
