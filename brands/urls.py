from django.urls import path
from brands.Views.BrandView import BrandView
from brands.Views.SyncBrandView import SyncBrandView

 
 
# specify URL Path for rest_framework
urlpatterns = [
    path('', BrandView.as_view(), name='brands'),
    path('sync/', SyncBrandView.as_view(), name='sync-brands'),
]