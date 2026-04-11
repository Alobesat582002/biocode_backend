from django.urls import path
from .views import (
    CreateMedicalRecordAPIView, 
    PatientCalendarAPIView,
    PatientMedicalHistoryAPIView 
)

urlpatterns = [
    path('create/', CreateMedicalRecordAPIView.as_view(), name='create_medical_record'),
    path('calendar/', PatientCalendarAPIView.as_view(), name='patient_calendar'),
    path('history/', PatientMedicalHistoryAPIView.as_view(), name='medical_history'),
]