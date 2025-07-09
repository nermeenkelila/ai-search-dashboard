# basic URL Configurations
from django.urls import include, path
from rest_framework import routers
from .views import ClientInteractionView
 
 
# specify URL Path for rest_framework
urlpatterns = [
    path('interactions/', ClientInteractionView.as_view(), name='interactions'),
]