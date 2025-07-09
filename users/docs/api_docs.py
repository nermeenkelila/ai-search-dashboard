from drf_spectacular.utils import extend_schema, OpenApiResponse, extend_schema_view, OpenApiRequest, OpenApiParameter, OpenApiTypes
from users.Serializers.PasswordResetRequestSerializer import PasswordResetRequestSerializer
from users.Serializers.PasswordResetSerializer import PasswordResetSerializer
from users.Serializers.UserSerializer import UserSerializer
from users.Serializers.RoleSerializer import RoleSerializer
from users.Repositories.IUserRepository import IUserRepository
from users.Serializers.EditPasswordSerializer import EditPasswordSerializer

login_docs = extend_schema(
    responses={
        200: {
                'type': 'object',
                'properties': {
                    'refresh': {'type': 'string', 'readOnly': True},
                    'access': {'type': 'string', 'readOnly': True},
                    'user': {
                        'type': 'object',
                        'properties': {
                            'id': {'type': 'integer', 'readOnly': True},
                            'email': {'type': 'string'},
                            'full_name': {'type': 'string'},
                            'roles': {'type': 'array'}
                        }
                    }
                }
            },
        400: OpenApiResponse(description="Validation error"),
    }
)

roles_docs = extend_schema(
    description='Retrieve a list of all roles',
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
        200: RoleSerializer(many=True),
        400: OpenApiResponse(description="Validation error"),
    }
)

users_docs = extend_schema_view(
    get=extend_schema(
        description='Retrieve a list of all users',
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
            200: UserSerializer(many=True),
            400: OpenApiResponse(description="Validation error"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
    post=extend_schema(
        description='create user',
        parameters=[
            OpenApiParameter(
                name='Authorization',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                description='Bearer Token',
                required=True
            )
        ],
        request = OpenApiRequest(request={
            'type': 'object',
            'required': ['full_name', 'email', 'roles'],
            'properties': {
                'full_name': {
                    'type': 'string'
                },
                'email': {
                    'type': 'string',
                    'format': 'email'
                },
                'password': {
                    'type': 'string'
                },
                'roles': {
                    'type': 'array',
                    'items': {
                        'type': 'string'
                    }
                }
            }
        }),
        # request= UserSerializer,
        responses={
            201: OpenApiResponse(response=UserSerializer),
            400: OpenApiResponse(description="Validation error"),
        }
    ),
)

users_details_docs = extend_schema_view(
    get=extend_schema(
        description='Retrieve user by id',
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
                description='User id',
                required=True
            )
        ],
        responses={
            200: UserSerializer,
            404: OpenApiResponse(description="Item not found"),
            401: OpenApiResponse(description="Authentication error")
        }
    ),
    patch=extend_schema(
        description='Update user',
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
                description='User id',
                required=True
            )
        ],
        request = UserSerializer,
        responses={
            200: OpenApiResponse(response=UserSerializer),
            400: OpenApiResponse(description="Validation error"),
            404: OpenApiResponse(description="Item not found"),
        }
    ),
    delete=extend_schema(
        description='Delete user',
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
                description='User id',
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

logout_docs = extend_schema(
    description='logout user',
    parameters=[
        OpenApiParameter(
            name='Authorization',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.HEADER,
            description='Bearer Token',
            required=True
        )
    ],
    request = OpenApiRequest(request={
            'type': 'object',
            'required': ['refresh'],
            'properties': {
                'refresh': {'type': 'string'},
            }
        }),
    responses={
        205:OpenApiResponse(description=""),
        401: OpenApiResponse(description="Authentication error"),
    }
)

password_reset_request_docs = extend_schema(
    description='Request password reset',
    parameters=[
        OpenApiParameter(
            name='Authorization',
            type=OpenApiTypes.STR,
            location=OpenApiParameter.HEADER,
            description='Bearer Token',
            required=False
        )
    ],
    request=PasswordResetRequestSerializer(repository=IUserRepository),
    responses={
        200:OpenApiResponse(description="Password reset link sent to your email."),
        400: OpenApiResponse(description="Validation error"),
    }
)

password_reset_confirm_docs = extend_schema(
    description='Confirm password reset',
    request=PasswordResetSerializer(repository=IUserRepository),
    responses={
        200:OpenApiResponse(description="Password reset successfully."),
        400: OpenApiResponse(description="Validation error"),
    }
)

edit_password_docs = extend_schema(
    description='Edit password',
    request=EditPasswordSerializer,
    responses={
        200:OpenApiResponse(description="Password reset successfully."),
        400: OpenApiResponse(description="Validation error"),
    }
)