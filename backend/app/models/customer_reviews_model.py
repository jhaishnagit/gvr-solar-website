from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class CustomerReviews(db.Model):
    __tablename__ = 'customer_reviews_t'
    __table_args__ = {'schema': 'public'}
    review_id = db.Column(BigInteger, Identity(), primary_key=True)
    customer_id = db.Column(BigInteger, ForeignKey("public.customer_profiles_t.customer_id"), nullable=False)
    service_id = db.Column(BigInteger, ForeignKey("public.services_t.service_id"), nullable=True)
    project_id = db.Column(BigInteger, ForeignKey("public.projects_t.project_id"), nullable=True)
    product_id = db.Column(BigInteger, ForeignKey("public.products_t.product_id"), nullable=True)
    rating = db.Column(SmallInteger, nullable=False)
    review_title = db.Column(Text, nullable=True)
    review_text = db.Column(Text, nullable=False)
    review_status = db.Column(Text, nullable=False, server_default=text("'PENDING'"))
    admin_reply = db.Column(Text, nullable=True)
    is_verified_customer = db.Column(Boolean, nullable=True, server_default=text('false'))
    moderated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    moderated_at = db.Column(DateTime(timezone=True), nullable=True)
    created_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    updated_by = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    deleted_at = db.Column(DateTime(timezone=True), nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
