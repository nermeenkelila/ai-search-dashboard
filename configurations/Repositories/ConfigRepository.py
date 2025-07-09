
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from injector import inject
from configurations.models import Config, BoostingRulesOrder
from rest_framework.utils import serializer_helpers
from .IConfigRepository import IConfigRepository

class ConfigRepository(BaseRepository, IConfigRepository):

    @inject
    def __init__(self): 
        super().__init__(SqlAdapterRepository(Config))

    def updateOrCreate(self, data: serializer_helpers.ReturnDict):
        return Config.objects.update_or_create(
            is_default= False,
            # semantic_keyword_weight= 0.4,
            defaults=data
        )
    
    def getFirstRow(self, is_default: bool):
        return Config.objects.filter(is_default= is_default).first()
    
    def updateOrCreateChild(self, config: Config, rule_order: dict):
        return BoostingRulesOrder.objects.update_or_create(
                    config=config,
                    entity_type=rule_order['entity_type'],
                    defaults=rule_order
                )
