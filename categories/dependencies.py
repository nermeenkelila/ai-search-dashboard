# from injector import Module, singleton
import injector
from categories.Repositories.ICategoryRepository import ICategoryRepository
from categories.Repositories.CategoryRepository import CategoryRepository

class CategoriesModule(injector.Module):
    def configure(self, binder):
        binder.bind(ICategoryRepository, to=CategoryRepository, scope=injector.singleton)