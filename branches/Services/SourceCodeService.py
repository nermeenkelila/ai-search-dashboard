
from integrations.Services.SourceCodeIntegration import SourceCodeIntegration
from branches.Repositories.ISourceCodeRepository import ISourceCodeRepository
from ..serializers import SourceCodeSerializer
from injector import inject

class SourceCodeService:

    @inject
    def __init__(self, repository: ISourceCodeRepository, integrationService: SourceCodeIntegration):
        self.repository = repository
        self.integrationService = integrationService

    def get(self):
        items = self.repository.filter(is_active=True)
        serializer = SourceCodeSerializer(items, many=True)
        return serializer
    
    def sync(self):
        response, status_code = self.integrationService.sync()
        return response, status_code


