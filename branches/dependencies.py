# from injector import Module, singleton
import injector
from branches.Repositories.ISourceCodeRepository import ISourceCodeRepository
from branches.Repositories.SourceCodeRepository import SourceCodeRepository

class BranchesModule(injector.Module):
    def configure(self, binder):
        binder.bind(ISourceCodeRepository, to=SourceCodeRepository, scope=injector.singleton)