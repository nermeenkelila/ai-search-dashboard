
from integrations.Services.CategoryIntegration import CategoryIntegration
from ..Repositories.ICategoryRepository import ICategoryRepository
from ..serializers import CategorySerializer
from injector import inject
from django.http.request import QueryDict


class CategoryService:

    @inject
    def __init__(self, repository: ICategoryRepository, integrationService: CategoryIntegration):
        self.repository = repository
        self.integrationService = integrationService

    def get(self, query_params: QueryDict):
        items = self.repository.filter(**query_params.dict())
        serializer = CategorySerializer(items, many=True)
        return serializer

    def sync(self):
        response, status_code = self.integrationService.sync()
        return response, status_code

