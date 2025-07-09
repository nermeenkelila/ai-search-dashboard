from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes
from configurations.Serializers.ConfigSerializer import ConfigSerializer

configurations_docs = extend_schema_view(
    get=extend_schema(
        description='Retrieve a list of all configurations',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            )
        ],
        responses={
            200: ConfigSerializer(many=True),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
    post=extend_schema(
        description='Create/Update configurations',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            )
        ],
        request=ConfigSerializer,
        responses={
            201: OpenApiResponse(response=ConfigSerializer),
            200: OpenApiResponse(response=ConfigSerializer),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
)
reset_configurations_docs = extend_schema_view(
    post=extend_schema(
        description='Reset parameter configurations to default',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            )
        ],
        responses={
            200: OpenApiResponse(response=ConfigSerializer),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    )
)