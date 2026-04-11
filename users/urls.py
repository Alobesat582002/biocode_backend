from django.urls import path
from .views import (
    RegisterUserAPIView ,
    LoginAPIView ,
      UserProfileAPIView ,
        UpdateProfileAPIView ,
        DoctorDashboardAPIView ,
        RequestPasswordResetAPIView,
        ResetPasswordAPIView
)
urlpatterns = [
    path('register/', RegisterUserAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('profile/', UserProfileAPIView.as_view(), name='profile'),
    path('profile/update/', UpdateProfileAPIView.as_view(), name='update_profile'),
    path('dashboard/statistics/', DoctorDashboardAPIView.as_view(), name='doctor_dashboard'),
    # OTP url
    path('password-reset/request/', RequestPasswordResetAPIView.as_view(), name='request_reset'),
    path('password-reset/confirm/', ResetPasswordAPIView.as_view(), name='confirm_reset'),
]