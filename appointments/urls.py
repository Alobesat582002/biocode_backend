from django.urls import path
from .views import (
    RequestAppointmentAPIView,
    DoctorAppointmentsAPIView,
    UpdateAppointmentStatusAPIView, 
    PatientAppointmentsAPIView
)

urlpatterns = [
    path('request/', RequestAppointmentAPIView.as_view(), name='request_appointment'),
    path('doctor-list/', DoctorAppointmentsAPIView.as_view(), name='doctor_appointments'),
    path('patient-list/', PatientAppointmentsAPIView.as_view(), name='patient_appointments'),
    path('update-status/<int:appointment_id>/', UpdateAppointmentStatusAPIView.as_view(), name='update_appointment_status'),
]