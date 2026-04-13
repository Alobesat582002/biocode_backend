from django.urls import path
from .views import (
    CreateMedicalRecordAPIView, 
    PatientCalendarAPIView,
    PatientMedicalHistoryAPIView,
    TestMedicationReminderAPIView,
    ManageMedicalRecordAPIView
)

urlpatterns = [
    path('create/', CreateMedicalRecordAPIView.as_view(), name='create_medical_record'),
    path('calendar/', PatientCalendarAPIView.as_view(), name='patient_calendar'),
    path('history/', PatientMedicalHistoryAPIView.as_view(), name='medical_history'),
    path('test-reminder/', TestMedicationReminderAPIView.as_view(), name='test_medication_reminder'),
    path('<int:record_id>/', ManageMedicalRecordAPIView.as_view(), name='manage_medical_record'),
]