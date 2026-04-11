from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from users.repositories.user_repository import UserRepository
from .file_service import FileService

class UserService:
    @staticmethod
    def register_user(validated_data):
        user = UserRepository.create_user(validated_data)
        if user.role == 'PATIENT':
            UserRepository.create_patient_profile(user)
        elif user.role == 'DOCTOR':
            UserRepository.create_doctor_profile(user)
        return user

    @staticmethod
    def login_user(username, password):
        user = authenticate(username=username, password=password)
        if not user:
            raise Exception("اسم المستخدم أو كلمة المرور غير صحيحة")
        refresh = RefreshToken.for_user(user)
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user_type': user.role,
            'username': user.username
        }

    @staticmethod
    def update_profile(user, validated_data, files=None):
        # معالجة الصور المرفوعة
        if files:
            if 'profile_picture' in files:
                url = FileService.upload_image(files['profile_picture'], folder_name="profiles")
                validated_data['profile_picture'] = url
            if 'certificate' in files and user.role == 'DOCTOR':
                url = FileService.upload_image(files['certificate'], folder_name="certificates")
                validated_data['certificate'] = url

        # التحديث في قاعدة البيانات
        if user.role == 'PATIENT':
            return UserRepository.update_patient_profile(user, validated_data)
        elif user.role == 'DOCTOR':
            return UserRepository.update_doctor_profile(user, validated_data)