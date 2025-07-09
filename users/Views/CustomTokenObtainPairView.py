from django.shortcuts import render
from rest_framework_simplejwt.views import TokenObtainPairView
from users.docs.api_docs import login_docs
from users.Serializers.CustomTokenObtainPairSerializer import CustomTokenObtainPairSerializer
# Create your views here.

@login_docs
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer