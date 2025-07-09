
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.models import Group
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from users.Serializers.RoleSerializer import RoleSerializer
from users.models import CustomUser, Settings
from django.contrib.auth.hashers import make_password
from users.Serializers.SettingsSerializer import SettingsSerializer

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=False,
        validators=[validate_password]
        )
    # role = serializers.CharField(write_only=True)
    username = serializers.CharField(write_only=True)
    email = serializers.EmailField(
        validators=[UniqueValidator(queryset=CustomUser.objects.all())]
    )
    # role = RoleSerializer(many=False, read_only=True, source='groups')
    roles = serializers.SlugRelatedField(
        many=True, 
        queryset= Group.objects.all(),
        slug_field='name',
        source='groups',
        # read_only=True
    )

    settings = SettingsSerializer(required=False)

    class Meta:
        model = CustomUser
        fields = ('id','email', 'full_name','username', 'password', 'roles', 'settings')


    def update(self, instance, validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data['password'])
        if 'settings' in validated_data:
            settings = validated_data.pop('settings')
            Settings.objects.update_or_create(customUser=instance,defaults=settings)
        return super().update(instance, validated_data)