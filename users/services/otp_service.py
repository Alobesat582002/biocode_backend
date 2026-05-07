import random
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from ..models import OTPRecord, PendingRegistration
from ..tasks import send_otp_email_task, send_registration_otp_email_task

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

    # ─── Registration OTP Methods ─────────────────────────────────────────────

    @staticmethod
    def generate_registration_otp(validated_data):
        """
        حفظ بيانات التسجيل مؤقتاً مع كود OTP وإرساله للإيميل.
        يتحقق أولاً أن الإيميل واسم المستخدم غير مسجلين مسبقاً.
        """
        email = validated_data['email']
        username = validated_data['username']

        # التحقق أن الإيميل غير مسجل مسبقاً
        if User.objects.filter(email=email).exists():
            raise ValueError("هذا البريد الإلكتروني مسجل بالفعل.")

        # التحقق أن اسم المستخدم غير مسجل مسبقاً
        if User.objects.filter(username=username).exists():
            raise ValueError("اسم المستخدم مستخدم بالفعل.")

        # توليد كود OTP
        otp_code = str(random.randint(100000, 999999))

        # حذف أي طلبات تسجيل سابقة لنفس الإيميل
        PendingRegistration.objects.filter(email=email).delete()

        # حفظ البيانات مؤقتاً مع تشفير كلمة المرور
        PendingRegistration.objects.create(
            username=username,
            email=email,
            password_hash=make_password(validated_data['password']),
            role=validated_data.get('role', 'PATIENT'),
            phone_number=validated_data.get('phone_number', ''),
            otp_code=otp_code,
        )

        # إرسال الكود عبر Celery
        send_registration_otp_email_task.delay(email, otp_code)

        return True

    @staticmethod
    def verify_registration_otp(email, otp_code):
        """
        التحقق من كود OTP للتسجيل وإرجاع البيانات المحفوظة لإنشاء الحساب.
        """
        pending = PendingRegistration.objects.filter(
            email=email, otp_code=otp_code
        ).order_by('-created_at').first()

        if not pending:
            raise ValueError("رمز التحقق غير صحيح.")

        if not pending.is_valid():
            raise ValueError("انتهت صلاحية رمز التحقق. أعد إرسال الكود.")

        # إرجاع البيانات المحفوظة
        data = {
            'username': pending.username,
            'email': pending.email,
            'password_hash': pending.password_hash,
            'role': pending.role,
            'phone_number': pending.phone_number,
        }

        # حذف السجل المؤقت بعد التحقق الناجح
        pending.delete()

        return data