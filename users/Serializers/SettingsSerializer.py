
from rest_framework import serializers
from users.models import Settings

class SettingsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Settings
        fields = ('preferred_language', 'is_enabled_2FA')
