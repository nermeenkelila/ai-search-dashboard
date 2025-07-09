# from injector import Module, singleton
import injector
from configurations.Repositories.IConfigRepository import IConfigRepository
from configurations.Repositories.ConfigRepository import ConfigRepository

class ConfigurationsModule(injector.Module):
    def configure(self, binder):
        binder.bind(IConfigRepository, to=ConfigRepository, scope=injector.singleton)