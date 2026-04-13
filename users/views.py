from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated , AllowAny
from .services.otp_service import OTPService
from .serializers import (
    UserRegistrationSerializer, 
    UserLoginSerializer, 
    PatientProfileSerializer, 
    DoctorProfileSerializer
)
from .services.user_service import UserService
from .services.doctor_dashboard_service import DoctorDashboardService

class RegisterUserAPIView(APIView):
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                UserService.register_user(serializer.validated_data)
                return Response({
                    "message": "تم إنشاء الحساب بنجاح",
                    "user_type": serializer.validated_data.get('role', 'PATIENT')
                }, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LoginAPIView(APIView):
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                # إرسال البيانات للـ Service للتحقق والتوليد
                tokens_data = UserService.login_user(
                    serializer.validated_data['username'],
                    serializer.validated_data['password']
                )
                return Response(tokens_data, status=status.HTTP_200_OK)
                
            except Exception as e:
                # في حال كانت البيانات خاطئة
                return Response({"error": str(e)}, status=status.HTTP_401_UNAUTHORIZED)
                
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
class UserProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        data = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "phone_number": user.phone_number,
            "profile_details": {}
        }

        # جلب البيانات الإضافية بناءً على نوع المستخدم
        if user.role == 'PATIENT' and hasattr(user, 'patient_profile'):
            from .serializers import PatientProfileSerializer
            data["profile_details"] = PatientProfileSerializer(user.patient_profile).data
        elif user.role == 'DOCTOR' and hasattr(user, 'doctor_profile'):
            from .serializers import DoctorProfileSerializer
            data["profile_details"] = DoctorProfileSerializer(user.doctor_profile).data
            
        return Response(data, status=status.HTTP_200_OK)
    

    # 🟢 واجهة تحديث البيانات المحمية 🟢
class UpdateProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request):
        user = request.user

        # نسخ البيانات وحذف حقول الملفات
        data = request.data.copy()
        data.pop('profile_picture', None)
        data.pop('certificate', None)

        # phone_number ينتمي لموديل User وليس للـ Profile — نستخرجه ونحفظه مباشرة
        phone_number = data.pop('phone_number', None)
        if phone_number is not None:
            user.phone_number = phone_number
            user.save(update_fields=['phone_number'])

        if user.role == 'PATIENT':
            serializer = PatientProfileSerializer(user.patient_profile, data=data, partial=True)
        elif user.role == 'DOCTOR':
            serializer = DoctorProfileSerializer(user.doctor_profile, data=data, partial=True)
        else:
            return Response({"error": "نوع المستخدم غير صالح"}, status=status.HTTP_400_BAD_REQUEST)

        if serializer.is_valid():
            try:
                # نمرر البيانات المعتمدة والملفات للخدمة
                UserService.update_profile(user, serializer.validated_data, files=request.FILES)
                return Response(
                    {"message": "تم تحديث الملف بنجاح"},
                    status=status.HTTP_200_OK
                )
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class DoctorDashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # حماية: التأكد أن من يطلب الإحصائيات هو طبيب
        if user.role != 'DOCTOR':
            return Response({"error": "غير مصرح. هذه اللوحة مخصصة للأطباء فقط."}, status=status.HTTP_403_FORBIDDEN)

        try:
            # جلب الإحصائيات المجمعة من الخدمة
            stats = DoctorDashboardService.get_statistics(doctor=user)
            
            return Response({
                "message": "تم جلب إحصائيات لوحة التحكم بنجاح",
                "statistics": stats
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({"error": f"حدث خطأ أثناء جلب الإحصائيات: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

class RequestPasswordResetAPIView(APIView):
    """API لاستقبال الإيميل وطلب الـ OTP"""
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        if not email:
            return Response({"error": "يرجى إدخال البريد الإلكتروني."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            OTPService.generate_and_send_otp(email)
            return Response({"message": "تم إرسال رمز التحقق (OTP) إلى بريدك بنجاح."}, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class ResetPasswordAPIView(APIView):
    """API لاستقبال الـ OTP والباسورد الجديدة لتغييرها"""
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        otp_code = request.data.get('otp_code')
        new_password = request.data.get('new_password')

        if not all([email, otp_code, new_password]):
            return Response({"error": "يرجى إدخال البريد، الرمز، وكلمة المرور الجديدة."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            OTPService.verify_otp_and_reset_password(email, otp_code, new_password)
            return Response({"message": "تم تغيير كلمة المرور بنجاح! يمكنك تسجيل الدخول الآن."}, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)