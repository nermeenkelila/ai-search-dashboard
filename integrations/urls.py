from django.urls import path
from .views import APIKeyView
 
 
# specify URL Path for rest_framework
urlpatterns = [
    path('', APIKeyView.as_view(), name='api-key'),
]