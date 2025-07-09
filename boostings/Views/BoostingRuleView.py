from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from ..Services.BoostingRuleService import BoostingRuleService
from injector import inject
from ..docs.api_docs import boosting_rules_docs
from users.permissions import IsSearchManager, IsSuperAdmin

@boosting_rules_docs
class BoostingRuleView(APIView):

    permission_classes = [IsAuthenticated, IsSuperAdmin|IsSearchManager]

    @inject
    def __init__(self, service: BoostingRuleService=None):
        self.service = service

    def get(self, request) -> Response:
        response = self.service.get(request.query_params)
        return Response(response, status=200)

    def post(self, request) -> Response:
        data, status = self.service.post(request.data)
        return Response(data, status=status)