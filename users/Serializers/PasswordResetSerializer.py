
from injector import inject
from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import AccessToken
from django.contrib.auth.password_validation import validate_password
from users.Repositories.IUserRepository import IUserRepository


class PasswordResetSerializer(serializers.Serializer):

    token = serializers.CharField(required=True)
    new_password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password]
        )
    
    @inject
    def __init__(self, *args,  repository: IUserRepository, **kwargs):
        super().__init__(*args, **kwargs)
        self.repository = repository
    
    def validate(self, data):
        try:
            # Verify the token
            access_token = AccessToken(data['token'])
            user_id = access_token['user_id']
            self.user = self.repository.get(id=user_id)
        except Exception as e:
            raise serializers.ValidationError("Invalid or expired token.")
        return data
    
    def save(self):
        self.user.set_password(self.validated_data['new_password'])
        self.user.save()
        return self.user