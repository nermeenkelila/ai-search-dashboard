# from injector import Module, singleton
import injector
from brands.Repositories.IBrandRepository import IBrandRepository
from brands.Repositories.BrandRepository import BrandRepository

class BrandsModule(injector.Module):
    def configure(self, binder):
        binder.bind(IBrandRepository, to=BrandRepository, scope=injector.singleton)