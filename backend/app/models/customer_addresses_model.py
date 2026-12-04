from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class CustomerAddresses(db.Model):
    __tablename__ = 'customer_addresses_t'
    __table_args__ = {'schema': 'public'}
    address_id = db.Column(BigInteger, Identity(), primary_key=True)
    customer_id = db.Column(BigInteger, ForeignKey("public.customer_profiles_t.customer_id"), nullable=False)
    address_type = db.Column(String(30), nullable=False)
    contact_person = db.Column(Text, nullable=True)
    contact_mobile = db.Column(String(20), nullable=True)
    address_line1 = db.Column(Text, nullable=False)
    address_line2 = db.Column(Text, nullable=True)
    landmark = db.Column(Text, nullable=True)
    village = db.Column(Text, nullable=True)
    city = db.Column(Text, nullable=True)
    district = db.Column(Text, nullable=True)
    state = db.Column(Text, nullable=True)
    country_code = db.Column(CHAR(2), nullable=True, server_default=text("'IN'"))
    pincode = db.Column(String(10), nullable=True)
    latitude = db.Column(Numeric(9,6), nullable=True)
    longitude = db.Column(Numeric(9,6), nullable=True)
    is_default = db.Column(Boolean, nullable=True, server_default=text('false'))
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
