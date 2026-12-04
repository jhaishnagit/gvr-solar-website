from ..repositories.subsidy_schemes_repository import SubsidySchemesRepository
from .base import BaseService


class SubsidySchemesService(BaseService):
    repository = SubsidySchemesRepository()
