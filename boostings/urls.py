from django.urls import path
from boostings.Views.BoostingRuleView import BoostingRuleView
from boostings.Views.BoostingRuleDetailsView import BoostingRuleDetailsView

 
 
# specify URL Path for rest_framework
urlpatterns = [
   path('', BoostingRuleView.as_view(), name='boostings'),
   path('<int:id>/', BoostingRuleDetailsView.as_view(), name='boostings'),
]