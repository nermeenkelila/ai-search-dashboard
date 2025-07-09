from django.urls import path
from configurations.Views.ConfigView import ConfigView
from configurations.Views.ResetConfigView import ResetConfigView
 
 
# specify URL Path for rest_framework
urlpatterns = [
   path('', ConfigView.as_view(), name='configurations'),
   path('reset/', ResetConfigView.as_view(), name='reset-configurations')
]