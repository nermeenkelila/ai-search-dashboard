from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes
from ..serializers import CategorySerializer

categories_list_docs = extend_schema(
    description='Retrieve a list of all categories',
    parameters=[
         OpenApiParameter(
            name='Authorization',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.HEADER,
            description='Bearer Token',
            required=True
        ),
        OpenApiParameter(
            name='language',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Filter by language',
            enum=["en","ar"]
        ),
    ],
    responses={
        200: CategorySerializer(many=True),
        400: OpenApiResponse(description="Validation error"),
        401: OpenApiResponse(description="Authentication error")
    }
)