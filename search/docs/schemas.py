
from drf_spectacular.utils import (
    OpenApiParameter,
)
from drf_spectacular.types import OpenApiTypes
searches_response = {
    'type': 'object',
    'properties': {
        "query": {'type': 'string'},
        "count": {'type': 'integer'},
        "success_rate": {'type': 'integer'},
    }

}

total_searches_response = {
    'type': 'object',
    'properties': {
        "query": {'type': 'string'},
        "num_of_result": {'type': 'integer'},
        "count": {'type': 'integer'},
        "success_rate": {'type': 'integer'},
    }

}

integration_parameters =[
         OpenApiParameter(
            name='API-KEY',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.HEADER,
            description='Api key',
            required=True
        ),
        OpenApiParameter(
            name='API-SECRET',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.HEADER,
            description='Api secret',
            required=True
        ),
]

