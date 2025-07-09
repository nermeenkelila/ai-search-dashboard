from boostings.serializers import BoostingRuleSerializer
import django.urls
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiResponse, OpenApiRequest
from drf_spectacular.types import OpenApiTypes
from .schemas import parameters, paginated_parameters

boosting_rules_docs = extend_schema_view(
    get=extend_schema(
        description='Retrieve a list of all Boosting rules',
        parameters= parameters + paginated_parameters,
        responses={
            200: BoostingRuleSerializer(many=True),
            # 200: {
            #     'type': 'object',
            #     'properties': {
            #         'count': {'type': 'integer'},
            #         'next': {'type': 'integer', 'nullable': True},
            #         'previous': {'type': 'integer','nullable': True},
            #         'data': BoostingRuleSerializer(many=True),
                        
            #     }
            # },
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
    post=extend_schema(
        description='Create new Boosting rules',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            )
        ],
        request=BoostingRuleSerializer,
        responses={
            201: OpenApiResponse(response=BoostingRuleSerializer),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
    patch=extend_schema(
        description='Update boosting rule status',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            ),
            OpenApiParameter(
                name='id',
                type=OpenApiTypes.INT,
                location=OpenApiParameter.PATH,
                description='boosting rule id',
                required=True
            )
        ],
        request=BoostingRuleSerializer,
        responses={
            200: OpenApiResponse(response=BoostingRuleSerializer),
            404: OpenApiResponse(description="Item not found"),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
    delete=extend_schema(
        description='Delete boosting rule',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            ),
            OpenApiParameter(
                name='id',
                type=OpenApiTypes.INT,
                location=OpenApiParameter.PATH,
                description='boosting rule id',
                required=True
            )
        ],
        responses={
            204: OpenApiResponse(description="Item deleted"),
            400: OpenApiResponse(description="Validation error"),
            404: OpenApiResponse(description="Item not found"),
        }
    ),
)