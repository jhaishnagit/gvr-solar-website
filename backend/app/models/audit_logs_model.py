from sqlalchemy import BigInteger, SmallInteger, Integer, String, CHAR, Text, DateTime, Boolean, Numeric, Date, ForeignKey, Identity, text
from sqlalchemy.dialects.postgresql import JSONB, INET
from .schema import db


class AuditLogs(db.Model):
    __tablename__ = 'audit_logs_t'
    __table_args__ = {'schema': 'public'}
    audit_id = db.Column(BigInteger, Identity(), primary_key=True)
    actor_user_id = db.Column(BigInteger, ForeignKey("public.users_t.user_id"), nullable=True)
    module_name = db.Column(Text, nullable=False)
    action_type = db.Column(Text, nullable=False)
    entity_type = db.Column(Text, nullable=True)
    entity_id = db.Column(BigInteger, nullable=True)
    old_data = db.Column(JSONB, nullable=True)
    new_data = db.Column(JSONB, nullable=True)
    request_id = db.Column(Text, nullable=True)
    ip_address = db.Column(INET, nullable=True)
    created_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
    updated_at = db.Column(DateTime(timezone=True), nullable=False, server_default=text('now()'))
