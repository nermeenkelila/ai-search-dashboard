from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from users.Views.EditPasswordView import EditPasswordView
from users.Views.RoleView import RoleView
from users.Views.CustomTokenObtainPairView import CustomTokenObtainPairView 
from users.Views.RegisterView import RegisterView
from users.Views.UserView import UserView
from users.Views.UserDetailsView import UserDetailsView
from users.Views.LogoutView import LogoutView
from users.Views.PasswordResetRequestView import PasswordResetRequestView
from users.Views.PasswordResetView import PasswordResetView
 
# specify URL Path for rest_framework
urlpatterns = [
   path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
   path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
   # path('register/', RegisterView.as_view(), name='register'),
   path('roles/', RoleView.as_view(), name='roles'),
   path('users/', UserView.as_view(), name='users'),
   path('users/<int:id>/', UserDetailsView.as_view(), name='users_details'),
   path('logout/', LogoutView.as_view(), name='logout'),
   path('reset-password/request/', PasswordResetRequestView.as_view(), name='password_reset_request'),
   path('reset-password/confirm/', PasswordResetView.as_view(), name='password_reset_confirm'),
   path('edit-password/', EditPasswordView.as_view(), name='change-password'),
 
]