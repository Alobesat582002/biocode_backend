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

class DoctorProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorProfile
        fields = ['specialization', 'clinic_latitude', 'clinic_longitude', 'license_number', 'profile_picture', 'certificate']