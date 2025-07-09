# from injector import Module, singleton
import injector
from .Repositories.IClientInteractionRepository import IClientInteractionRepository
from .Repositories.ClientInteractionRepository import ClientInteractionRepository

class EventsModule(injector.Module):
    def configure(self, binder):
        binder.bind(IClientInteractionRepository, to=ClientInteractionRepository, scope=injector.singleton)