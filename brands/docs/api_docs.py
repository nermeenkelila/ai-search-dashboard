from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes
from brands.serializers import BrandSerializer

brands_list_docs = extend_schema(
    description='Retrieve a list of all brands',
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
        200: BrandSerializer(many=True),
        400: OpenApiResponse(description="Validation error"),
        401: OpenApiResponse(description="Authentication error")
    }
)