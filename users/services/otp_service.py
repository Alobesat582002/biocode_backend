import random
from django.contrib.auth import get_user_model
from ..models import OTPRecord
from ..tasks import send_otp_email_task

User = get_user_model()

class OTPService:
    @staticmethod
    def generate_and_send_otp(email):
        """إنشاء رمز مكون من 6 أرقام، حفظه، وإرساله عبر Celery"""
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise ValueError("هذا البريد الإلكتروني غير مسجل في النظام.")

       
        otp_code = str(random.randint(100000, 999999))

        
        OTPRecord.objects.filter(user=user, is_used=False).update(is_used=True)

  
        OTPRecord.objects.create(user=user, otp_code=otp_code)

        
        send_otp_email_task.delay(user.email, otp_code)
        
        return True

    @staticmethod
    def verify_otp_and_reset_password(email, otp_code, new_password):
        """التأكد من صحة الرمز وتغيير كلمة المرور"""
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise ValueError("المستخدم غير موجود.")

    
        otp_record = OTPRecord.objects.filter(user=user, otp_code=otp_code).order_by('-created_at').first()

        
        if not otp_record or not otp_record.is_valid():
            raise ValueError("رمز التحقق غير صحيح أو انتهت صلاحيته.")

        
        user.set_password(new_password)
        user.save()

       
        otp_record.is_used = True
        otp_record.save()

        return True