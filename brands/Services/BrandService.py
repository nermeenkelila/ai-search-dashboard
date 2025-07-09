
from integrations.Services.BrandsIntegration import BrandsIntegration
from ..Repositories.IBrandRepository import IBrandRepository
from ..serializers import BrandSerializer
from injector import inject

class BrandService:

    @inject
    def __init__(self, repository: IBrandRepository, integrationService: BrandsIntegration):
        self.repository = repository
        self.integrationService = integrationService

    def get(self):
        items = self.repository.all()
        serializer = BrandSerializer(items, many=True)
        return serializer
    
    def sync(self):
        response, status_code = self.integrationService.sync()
        return response, status_code


