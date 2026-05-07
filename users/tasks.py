from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_otp_email_task(user_email, otp_code):
    """
    مهمة خلفية لإرسال رمز التحقق OTP إلى بريد المستخدم
    """
    subject = "رمز استرجاع كلمة المرور - BIO CODE 🔐"
    message = f"""
    مرحباً بك في نظام BIO CODE،
    
    لقد تلقينا طلباً لإعادة ضبط كلمة المرور الخاصة بحسابك.
    رمز التحقق (OTP) الخاص بك هو: {otp_code}
    
    ⚠️ تنبيه: هذا الرمز صالح لمدة 10 دقائق فقط ولا تشاركه مع أي شخص.
    إذا لم تكن أنت من طلب تغيير كلمة المرور، يرجى تجاهل هذا البريد.
    """
    
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[user_email],
            fail_silently=False,
        )
        return f"تم إرسال رمز OTP إلى {user_email}"
    except Exception as e:
        return f"فشل إرسال الـ OTP: {str(e)}"


@shared_task
def send_registration_otp_email_task(user_email, otp_code):
    """
    مهمة خلفية لإرسال رمز تأكيد الإيميل عند التسجيل
    """
    subject = "رمز تأكيد البريد الإلكتروني - BIO CODE ✉️"
    message = f"""
    مرحباً بك في نظام BIO CODE،
    
    شكراً لتسجيلك معنا! لإكمال إنشاء حسابك، يرجى إدخال رمز التحقق التالي:
    
    🔑 رمز التحقق: {otp_code}
    
    ⚠️ تنبيه: هذا الرمز صالح لمدة 10 دقائق فقط.
    إذا لم تكن أنت من قام بالتسجيل، يرجى تجاهل هذا البريد.
    """
    
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[user_email],
            fail_silently=False,
        )
        return f"تم إرسال رمز تأكيد التسجيل إلى {user_email}"
    except Exception as e:
        return f"فشل إرسال رمز التأكيد: {str(e)}"