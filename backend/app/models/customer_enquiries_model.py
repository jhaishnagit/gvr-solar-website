from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class CustomerEnquiries(db.Model):
    __tablename__ = 'customer_enquiries_t'
    __table_args__ = {'schema': 'public'}
    enquiry_id = db.Column(BigInteger, Identity(), primary_key=True)
    enquiry_number = db.Column(String(50), nullable=False)
    customer_id = db.Column(BigInteger, ForeignKey("public.customer_profiles_t.customer_id"), nullable=True)
    customer_name = db.Column(Text, nullable=False)
    mobile_number = db.Column(String(20), nullable=False)
    email = db.Column(Text, nullable=True)
    service_id = db.Column(BigInteger, ForeignKey("public.services_t.service_id"), nullable=True)
    product_id = db.Column(BigInteger, ForeignKey("public.products_t.product_id"), nullable=True)
    enquiry_type = db.Column(Text, nullable=True)
    enquiry_source = db.Column(Text, nullable=True, server_default=text("'WEBSITE'"))
    customer_type = db.Column(Text, nullable=True)
    property_type = db.Column(Text, nullable=True)
    installation_address = db.Column(Text, nullable=True)
    pincode = db.Column(String(10), nullable=True)
    required_capacity_kw = db.Column(Numeric, nullable=True)
    monthly_electricity_bill = db.Column(Numeric, nullable=True)
    estimated_budget = db.Column(Numeric, nullable=True)
    message = db.Column(Text, nullable=True)
    priority = db.Column(Text, nullable=True, server_default=text("'NORMAL'"))
    enquiry_status = db.Column(Text, nullable=False, server_default=text("'NEW'"))
    admin_remarks = db.Column(Text, nullable=True)
    closed_at = db.Column(DateTime(timezone=True), nullable=True)
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
