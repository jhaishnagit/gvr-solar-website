from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class Projects(db.Model):
    __tablename__ = 'projects_t'
    __table_args__ = {'schema': 'public'}
    project_id = db.Column(BigInteger, Identity(), primary_key=True)
    project_code = db.Column(Text, nullable=False)
    customer_id = db.Column(BigInteger, ForeignKey("public.customer_profiles_t.customer_id"), nullable=True)
    enquiry_id = db.Column(BigInteger, ForeignKey("public.customer_enquiries_t.enquiry_id"), nullable=True)
    service_id = db.Column(BigInteger, ForeignKey("public.services_t.service_id"), nullable=True)
    project_name = db.Column(Text, nullable=False)
    slug = db.Column(String(270), nullable=False)
    public_location = db.Column(Text, nullable=True)
    installation_address_id = db.Column(BigInteger, nullable=True)
    capacity_kw = db.Column(Numeric, nullable=True)
    panel_count = db.Column(Integer, nullable=True)
    annual_generation_kwh = db.Column(Numeric, nullable=True)
    description = db.Column(Text, nullable=True)
    start_date = db.Column(Date, nullable=True)
    completion_date = db.Column(Date, nullable=True)
    project_status = db.Column(Text, nullable=True, server_default=text("'PLANNED'"))
    publish_status = db.Column(String(20), nullable=False, server_default=text("'DRAFT'"))
    is_featured = db.Column(Boolean, nullable=True, server_default=text('false'))
    published_at = db.Column(DateTime(timezone=True), nullable=True)
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
