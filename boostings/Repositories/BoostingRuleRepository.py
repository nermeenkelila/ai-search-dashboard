
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from boostings.models import BoostingRule
from injector import inject
from .IBoostingRuleRepository import IBoostingRuleRepository

class BoostingRuleRepository(BaseRepository, IBoostingRuleRepository):

    @inject
    def __init__(self): 
        super().__init__(SqlAdapterRepository(BoostingRule))
