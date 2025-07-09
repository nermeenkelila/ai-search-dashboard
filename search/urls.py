# basic URL Configurations
from django.urls import path
from search.views.TotalSearchesView import TotalSearchesView
from .views.TopSearchesView import TopSearchesView
from .views.StatsView import StatsView
from .views.QueryLogsView import QueryLogsView
from .views.SearchVolumeView import SearchVolumeView
from .views.UniqueSearchesView import UniqueSearchesView
from .views.ZeroResultSearchesView import ZeroResultSearchesView
 
 
# specify URL Path for rest_framework
urlpatterns = [
    path('logs/', QueryLogsView.as_view(), name='logs'),
    path('stats/', StatsView.as_view(), name='stats'),
    path('top-searches/', TopSearchesView.as_view(), name='top-searches'),
    path('search-volume/', SearchVolumeView.as_view(), name='top-searches'),
    path('stats/total/', TotalSearchesView.as_view(), name='total-searches'),
    path('stats/unique/', UniqueSearchesView.as_view(), name='unique-searches'),
    path('stats/zero-result-queries/', ZeroResultSearchesView.as_view(), name='zero-result-queries'),
]