from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes
from branches.serializers import SourceCodeSerializer

source_codes_list_docs = extend_schema(
    description='Retrieve a list of all source codes',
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
        200: SourceCodeSerializer(many=True),
        400: OpenApiResponse(description="Validation error"),
        401: OpenApiResponse(description="Authentication error")
    }
)