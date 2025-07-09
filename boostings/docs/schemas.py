
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiResponse
from drf_spectacular.types import OpenApiTypes

paginated_parameters=[
        OpenApiParameter('page', OpenApiTypes.INT, OpenApiParameter.QUERY),
        OpenApiParameter('page_size', OpenApiTypes.INT, OpenApiParameter.QUERY),
]

parameters =[
        OpenApiParameter(
            name='Authorization',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.HEADER,
            description='Bearer Token',
            required=True
        ),
        OpenApiParameter(
            name='criteria',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Filter by boosting criteria for multiselect ex: category,brand',
            enum=["category","brand", "product"]
        ),
        OpenApiParameter(
            name='status',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Filter by Status for multiselect ex:  active,paused,ended',
            enum=["active", "paused", "ended"]
        ),
]