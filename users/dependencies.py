# from injector import Module, singleton
import injector
from users.Repositories.IUserRepository import IUserRepository
from users.Repositories.UserRepository import UserRepository

class UsersModule(injector.Module):
    def configure(self, binder):
        binder.bind(IUserRepository, to=UserRepository, scope=injector.singleton)