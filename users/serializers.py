from rest_framework import serializers
from .models import User
from .models import User, PatientProfile, DoctorProfile

class UserRegistrationSerializer(serializers.ModelSerializer):
    # نجعل كلمة المرور Write_Only لأسباب أمنية (لا ترجع في الـ Response)
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'role', 'phone_number']


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class PatientProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientProfile
        fields = ['chronic_disease', 'latitude', 'longitude', 'profile_picture']
        extra_kwargs = {
            'chronic_disease': {'required': False, 'allow_blank': True},
            'latitude':        {'required': False},
            'longitude':       {'required': False},
            'profile_picture': {'required': False},
        }

class DoctorProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorProfile
        fields = [
            'specialization', 'clinic_latitude', 'clinic_longitude',
            'license_number', 'profile_picture', 'certificate',
            'clinic_name', 'clinic_address', 'clinic_description',
            'clinic_services', 'consultation_fee',
        ]
        extra_kwargs = {
            'specialization':    {'required': False, 'allow_blank': True},
            'license_number':    {'required': False, 'allow_blank': True},
            'clinic_latitude':   {'required': False},
            'clinic_longitude':  {'required': False},
            'profile_picture':   {'required': False},
            'certificate':       {'required': False},
            'clinic_name':       {'required': False, 'allow_blank': True, 'allow_null': True},
            'clinic_address':    {'required': False, 'allow_blank': True, 'allow_null': True},
            'clinic_description':{'required': False, 'allow_blank': True, 'allow_null': True},
            'clinic_services':   {'required': False, 'allow_blank': True, 'allow_null': True},
            'consultation_fee':  {'required': False, 'allow_null': True},
        }

from .models import Notification

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'title', 'message', 'notification_type', 'is_read', 'created_at']