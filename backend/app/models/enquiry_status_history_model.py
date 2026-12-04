from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class EnquiryStatusHistory(db.Model):
    __tablename__ = 'enquiry_status_history_t'
    __table_args__ = {'schema': 'public'}
    history_id = db.Column(BigInteger, Identity(), primary_key=True)
    enquiry_id = db.Column(BigInteger, ForeignKey("public.customer_enquiries_t.enquiry_id"), nullable=False)
    old_status = db.Column(Text, nullable=True)
    new_status = db.Column(Text, nullable=False)
    remarks = db.Column(Text, nullable=True)
    changed_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    changed_at = db.Column(DateTime(timezone=True), nullable=True, server_default=text('now()'))
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
