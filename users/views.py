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


class RegisterRequestOTPAPIView(APIView):
    """الخطوة 1: استقبال بيانات التسجيل وإرسال كود OTP للإيميل"""
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                OTPService.generate_registration_otp(serializer.validated_data)
                return Response({
                    "message": "تم إرسال رمز التحقق إلى بريدك الإلكتروني.",
                    "email": serializer.validated_data['email']
                }, status=status.HTTP_200_OK)
            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RegisterVerifyOTPAPIView(APIView):
    """الخطوة 2: التحقق من كود OTP وإنشاء الحساب فعلياً"""
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        otp_code = request.data.get('otp_code')

        if not email or not otp_code:
            return Response(
                {"error": "يرجى إدخال البريد الإلكتروني ورمز التحقق."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # التحقق من الكود واسترجاع البيانات المحفوظة
            pending_data = OTPService.verify_registration_otp(email, otp_code)

            # إنشاء المستخدم الفعلي باستخدام البيانات المحفوظة
            from .models import User
            user = User.objects.create(
                username=pending_data['username'],
                email=pending_data['email'],
                password=pending_data['password_hash'],  # كلمة المرور مشفرة مسبقاً
                role=pending_data['role'],
                phone_number=pending_data.get('phone_number', ''),
            )

            # إنشاء الملف الشخصي حسب الدور
            if user.role == 'PATIENT':
                from .repositories.user_repository import UserRepository
                UserRepository.create_patient_profile(user)
            elif user.role == 'DOCTOR':
                from .repositories.user_repository import UserRepository
                UserRepository.create_doctor_profile(user)

            return Response({
                "message": "تم تأكيد البريد وإنشاء الحساب بنجاح! 🎉",
                "user_type": user.role
            }, status=status.HTTP_201_CREATED)

        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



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

        # نسخ البيانات بأمان لتجنب أخطاء رفع الملفات الكبيرة (BufferedRandom copy error)
        data = request.data.dict() if hasattr(request.data, 'dict') else dict(request.data)
        
        data.pop('profile_picture', None)
        data.pop('certificate', None)

        # استخراج رقم الهاتف ومعالجة القيم الفارغة لتجنب خطأ UNIQUE constraint
        raw_phone = request.data.get('phone_number')
        if raw_phone is not None:
            phone_number = None if raw_phone in ["", "null", "undefined"] else raw_phone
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

class NotificationListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from .models import Notification
        from .serializers import NotificationSerializer
        notifications = Notification.objects.filter(user=request.user)
        serializer = NotificationSerializer(notifications, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class MarkNotificationReadAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, notif_id=None):
        from .models import Notification
        
        # If notif_id is provided, mark specific notification as read.
        # Otherwise, mark all user notifications as read.
        if notif_id:
            try:
                notif = Notification.objects.get(id=notif_id, user=request.user)
                notif.is_read = True
                notif.save()
                return Response({"message": "تم التحديد كمقروء"}, status=status.HTTP_200_OK)
            except Notification.DoesNotExist:
                return Response({"error": "الإشعار غير موجود"}, status=status.HTTP_404_NOT_FOUND)
        else:
            Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
            return Response({"message": "تم تحديد الكل كمقروء"}, status=status.HTTP_200_OK)