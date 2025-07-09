from django.urls import path
from branches.Views.SourceCodeView import SourceCodeView
from branches.Views.SyncSourceCodeView import SyncSourceCodeView

 
 
# specify URL Path for rest_framework
urlpatterns = [
    path('', SourceCodeView.as_view(), name='branches'),
    path('sync/', SyncSourceCodeView.as_view(), name='sync-branches'),
]