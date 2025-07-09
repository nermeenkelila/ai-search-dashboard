from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiExample,
    OpenApiRequest,
    OpenApiResponse
)
from drf_spectacular.types import OpenApiTypes
from search.docs.schemas import searches_response, integration_parameters, total_searches_response
from search.serializers import QueryLogsSerializer

parameters =[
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
            description='Filter by language for multiselect ex: en,ar',
            enum=["en","ar"]
        ),
        OpenApiParameter(
            name='platform',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Filter by platform for multiselect ex:  app,responsive,desktop',
            enum=["desktop", "app", "responsive"]
        ),
        OpenApiParameter(
            name='device',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Filter by device for multiselect ex:  ios,android',
            enum=["ios", "android"]
        ),
        OpenApiParameter(
            name='categories',
            type=OpenApiTypes.INT,
            location=OpenApiParameter.QUERY,
            description='Filter by categories integration_id',
            examples=[
                OpenApiExample(
                    'Example 1',
                    value='366,125',
                )
            ]
        ),
        OpenApiParameter(
            name='range',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Filter by date range',
            enum=["today", "this_week", "this_month", "this_quarter", "this_year"]
        ),
        OpenApiParameter(
            name='start_date',
            type=OpenApiTypes.DATE,
            location=OpenApiParameter.QUERY,
            description='Filter by start date in Y-m-d format',
            examples=[
                OpenApiExample(
                    'Example 1',
                    value='2025-05-20',
                )
            ]

        ),
        OpenApiParameter(
            name='end_date',
            type=OpenApiTypes.DATE,
            location=OpenApiParameter.QUERY,
            description='Filter by end date in Y-m-d format',
            examples=[
                OpenApiExample(
                    'Example 1',
                    value='2025-05-22',
                )
            ]

        ),
    ]

paginated_parameters=[
            OpenApiParameter('page', OpenApiTypes.INT, OpenApiParameter.QUERY),
            OpenApiParameter('page_size', OpenApiTypes.INT, OpenApiParameter.QUERY),
    ]

search_parameter = [
    OpenApiParameter(
            name='query',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            description='Filter by query text'
        ),
]
search_stats_docs = extend_schema(
    description='Retrieve total searches, unique queries, and zero-result rates',
    parameters= parameters,
    responses={
        200: {
                'type': 'object',
                'properties': {
                    'total_searches': {'type': 'integer'},
                    'unique_search_queries': {'type': 'integer'},
                    'zero_result_queries_percentage': {'type': 'integer'},
                }
            },
        400: OpenApiResponse(description="Validation error"),
        401: OpenApiResponse(description="Authentication error")
    }
)

searches_docs = extend_schema(
    description='Retrieve searche queries Details',
    parameters= parameters + paginated_parameters + search_parameter,
    responses={
        200: {
                'type': 'object',
                'properties': {
                    'count': {'type': 'integer'},
                    'next': {'type': 'integer', 'nullable': True},
                    'previous': {'type': 'integer','nullable': True},
                    'data': searches_response,
                        
                }
            },
        400: OpenApiResponse(description="Validation error"),
        401: OpenApiResponse(description="Authentication error")
        
    }
)

total_searches_docs = extend_schema(
    description='Retrieve searche queries Details',
    parameters= parameters + paginated_parameters + search_parameter,
    responses={
        200: {
                'type': 'object',
                'properties': {
                    'count': {'type': 'integer'},
                    'next': {'type': 'integer', 'nullable': True},
                    'previous': {'type': 'integer','nullable': True},
                    'data': total_searches_response,
                        
                }
            },
        400: OpenApiResponse(description="Validation error"),
        401: OpenApiResponse(description="Authentication error")
        
    }
)

searches_volumn_docs = extend_schema(
    description='Retrieve search volume graph data',
    parameters= parameters,
    responses={
        200: {
                'type': 'array',
                'items': {
                'type': 'object',
                'properties': {
                    'day': {'type': 'string', 'format': 'date'},
                    'count': {'type': 'integer'}
                }
            }
        },
        400: OpenApiResponse(description="Validation error"),
        401: OpenApiResponse(description="Authentication error")
        
    }
)

query_logs_docs = extend_schema_view(
    get=extend_schema(
        description='Retrieve a list of all query logs',
        responses={
            200: QueryLogsSerializer(many=True),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
    post=extend_schema(
        description='create search query logs',
        parameters= integration_parameters,
        request=QueryLogsSerializer,
        responses={
            201: OpenApiResponse(response=QueryLogsSerializer),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
)
