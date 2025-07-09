# from injector import Module, singleton
import injector
from boostings.Repositories.IBoostingRuleRepository import IBoostingRuleRepository
from boostings.Repositories.BoostingRuleRepository import BoostingRuleRepository

class BoostingModule(injector.Module):
    def configure(self, binder):
        binder.bind(IBoostingRuleRepository, to=BoostingRuleRepository, scope=injector.singleton)