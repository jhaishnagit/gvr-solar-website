from ..repositories.audit_logs_repository import AuditLogsRepository
from .base import BaseService


class AuditLogsService(BaseService):
    repository = AuditLogsRepository()
