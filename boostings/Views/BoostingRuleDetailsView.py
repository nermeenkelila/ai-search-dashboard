from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from ..Services.BoostingRuleService import BoostingRuleService
from injector import inject
from ..docs.api_docs import boosting_rules_docs
from users.permissions import IsSearchManager, IsSuperAdmin

@boosting_rules_docs
class BoostingRuleDetailsView(APIView):

    permission_classes = [IsAuthenticated, IsSuperAdmin|IsSearchManager]

    @inject
    def __init__(self, service: BoostingRuleService=None):
        self.service = service
    
    def patch(self, request, id: int):
       data, status = self.service.patch(request.data, id)
       return Response(data, status=status)
    
    def delete(self, request, id: int) -> Response:
        data, status = self.service.delete(id)
        return Response(data, status=status) 