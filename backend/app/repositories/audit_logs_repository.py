from ..models.audit_logs_model import AuditLogs
from .base import BaseRepository


class AuditLogsRepository(BaseRepository):
    model = AuditLogs
