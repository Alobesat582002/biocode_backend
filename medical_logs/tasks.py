from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
import time

@shared_task
def send_medication_reminder_task(patient_name, patient_email, medication_name, dosage):
    """
    تقوم هذه المهمة بإرسال بريد إلكتروني حقيقي للمريض لتذكيره بموعد الدواء.
    """
    subject = f"تذكير طبي من BIO CODE: حان موعد دواء {medication_name} 💊"
    message = f"""
    مرحباً {patient_name}،
    
    نتمنى لك دوام الصحة والعافية.
    هذا تذكير من نظام BIO CODE بأنه قد حان الآن موعد أخذ جرعتك من دواء:
    - اسم الدواء: {medication_name}
    - الجرعة: {dosage}
    
    مع تحيات،
    فريق BIO CODE المساعد.
    """
    
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[patient_email], 
            fail_silently=False,
        )
        return f"تم إرسال التذكير بنجاح إلى {patient_email}"
    except Exception as e:
        return f"فشل إرسال الإيميل: {str(e)}"