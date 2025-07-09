# from injector import Module, singleton
import injector
from .Repositories.IQueryLogsRepository import IQueryLogsRepository
from .Repositories.QueryLogsRepository import QueryLogsRepository

class SearchModule(injector.Module):
    def configure(self, binder):
        binder.bind(IQueryLogsRepository, to=QueryLogsRepository, scope=injector.singleton)