from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    RegisterUserAPIView,
    LoginAPIView,
    UserProfileAPIView,
    UpdateProfileAPIView,
    DoctorDashboardAPIView,
    RequestPasswordResetAPIView,
    ResetPasswordAPIView
)

urlpatterns = [
    # Auth Endpoints
    path('register/', RegisterUserAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    
    # Token management 
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Profile Endpoints
    path('profile/', UserProfileAPIView.as_view(), name='profile'),
    path('profile/update/', UpdateProfileAPIView.as_view(), name='update_profile'),
    
    # Password Reset flow
    path('password-reset/request/', RequestPasswordResetAPIView.as_view(), name='request_reset'),
    path('password-reset/confirm/', ResetPasswordAPIView.as_view(), name='confirm_reset'),
    
    # Doctor Specific
    path('dashboard/statistics/', DoctorDashboardAPIView.as_view(), name='doctor_dashboard'),
]