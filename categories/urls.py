from django.urls import path

from categories.Views.SyncCategoryView import SyncCategoryView
from .views import CategoryView
 
 
# specify URL Path for rest_framework
urlpatterns = [
    path('', CategoryView.as_view(), name='categories'),
    path('sync/', SyncCategoryView.as_view(), name='categories'),
]