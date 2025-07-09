from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes
from ..serializers import ClientInteractionSerializer

client_interaction_docs = extend_schema_view(
    post=extend_schema(
        description='Create/Update client interaction',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            )
        ],
        request=ClientInteractionSerializer,
        responses={
            201: OpenApiResponse(response=ClientInteractionSerializer),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
)