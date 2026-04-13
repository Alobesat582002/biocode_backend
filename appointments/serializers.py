from rest_framework import serializers
from .models import Appointment

class RequestAppointmentSerializer(serializers.Serializer):
    doctor_id = serializers.IntegerField()
    date = serializers.DateField()
    time = serializers.TimeField()
    notes = serializers.CharField(required=False, allow_blank=True)

class AppointmentSerializer(serializers.ModelSerializer):
   
    patient_name = serializers.CharField(source='patient.username', read_only=True)
    patient_phone = serializers.CharField(source='patient.phone_number', read_only=True)

    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'patient_name', 'patient_phone', 'date', 'reason', 'status', 'created_at']

class UpdateAppointmentStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['status']


class PatientAppointmentSerializer(serializers.ModelSerializer):
    # جلب اسم الطبيب المرتبط بالموعد
    doctor_name = serializers.CharField(source='doctor.username', read_only=True)

    class Meta:
        model = Appointment
        fields = ['id', 'doctor_name', 'date', 'reason', 'status', 'created_at']