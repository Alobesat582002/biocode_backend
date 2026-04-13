from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import datetime, timedelta


@shared_task(name='medical_logs.send_medication_reminder_task')
def send_medication_reminder_task(patient_name, patient_email, medication_name, dosage, dose_time=None):
    """
    وتقوم هذه المهمة بإرسال بريد إلكتروني HTML احترافي للمريض لتذكيره بموعد الدواء.
    يمكن استدعاؤها يدوياً (للاختبار) أو تلقائياً عبر Celery Beat.
    """
    time_info = f"<p style='margin: 5px 0; font-size: 16px;'><strong style='color: #4f46e5;'>وقت الجرعة:</strong> {dose_time}</p>" if dose_time else ""
    
    subject = f"تذكير طبي من BioCode: حان موعد دواء {medication_name} \U0001F48A"
    
    html_message = f"""
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f3f4f6; padding: 20px; }}
            .container {{ max-w-width: 600px; margin: 0 auto; background-color: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); }}
            .header {{ background-color: #2563eb; color: #ffffff; padding: 24px; text-align: center; }}
            .header h1 {{ margin: 0; font-size: 24px; display: inline-flex; align-items: center; gap: 8px; }}
            .content {{ padding: 32px 24px; color: #1f2937; line-height: 1.6; text-align: right; }}
            .pill-box {{ background-color: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 8px; padding: 16px; margin: 24px 0; }}
            .footer {{ background-color: #f8fafc; color: #64748b; padding: 16px; text-align: center; font-size: 14px; border-top: 1px solid #e2e8f0; }}
            .btn {{ display: inline-block; background-color: #2563eb; color: #ffffff; text-decoration: none; padding: 12px 24px; border-radius: 6px; font-weight: bold; margin-top: 16px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>BioCode</h1>
                <p style="margin-top: 8px; opacity: 0.9;">التقويم الذكي للأدوية</p>
            </div>
            <div class="content">
                <h2 style="color: #111827; margin-top: 0;">مرحباً {patient_name}،</h2>
                <p>نتمنى لك دوام الصحة والعافية.</p>
                <p>هذا تذكير من نظام <strong>BioCode</strong> الذكي بأنه قد حان الآن موعد أخذ جرعتك من الدواء الموصوف لك من قبل طبيبك:</p>
                
                <div class="pill-box">
                    <p style="margin: 5px 0; font-size: 18px;"><strong style="color: #059669;">اسم الدواء:</strong> {medication_name}</p>
                    <p style="margin: 5px 0; font-size: 16px;"><strong style="color: #4f46e5;">الجرعة:</strong> {dosage}</p>
                    {time_info}
                </div>
                
                <p>يُرجى الالتزام بمواعيد الأدوية للحصول على أفضل نتيجة علاجية. إذا كان لديك أي تفاعل غير طبيعي، تواصل مع طبيبك فوراً.</p>
            </div>
            <div class="footer">
                <p>مع تحيات،<br/>فريق عمل BioCode المساعد</p>
            </div>
        </div>
    </body>
    </html>
    """

    try:
        from django.core.mail import EmailMultiAlternatives
        from django.utils.html import strip_tags
        from users.services.notification_service import NotificationService
        
        text_content = strip_tags(html_message)
        msg = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=settings.EMAIL_HOST_USER,
            to=[patient_email]
        )
        msg.attach_alternative(html_message, "text/html")
        msg.send(fail_silently=False)
        
        try:
            # نحاول جلب المريض من قاعدة البيانات باستخدام الإيميل، للحصول على الكائن User
            from users.models import User
            patient_user = User.objects.filter(email=patient_email, role='PATIENT').first()
            if patient_user:
                NotificationService.send_notification(
                    user=patient_user,
                    title="تذكير بموعد الدواء",
                    message=f"حان الآن موعد أخذ جرعتك من دواء {medication_name} ({dosage})",
                    notification_type='MEDICATION'
                )
        except Exception as inner_e:
            pass # ignore notification failure if email succeeds
            
        return f"تم إرسال التذكير بنجاح إلى {patient_email}"
    except Exception as e:
        return f"فشل إرسال الإيميل: {str(e)}"


@shared_task(name='medical_logs.check_and_send_medication_reminders')
def check_and_send_medication_reminders():
    """
    المهمة الرئيسية للتقويم الذكي:
    - تُشغَّل تلقائياً كل ساعة عبر Celery Beat
    - تفحص جميع الأدوية النشطة لجميع المرضى
    - إذا كان موعد الجرعة القادمة خلال 15 دقيقة → ترسل إيميل تذكير فوراً
    """
    from .models import Medication

    now = timezone.localtime(timezone.now())
    today = now.date()
    reminders_sent = 0

    # جلب كل الأدوية النشطة (لم تنتهِ بعد)
    active_medications = Medication.objects.filter(
        start_date__lte=today,
        end_date__gte=today
    ).select_related('record__patient', 'record__doctor')

    for med in active_medications:
        patient = med.record.patient
        patient_email = patient.email
        patient_name = patient.get_full_name() or patient.username

        if not patient_email:
            continue

        # استخراج أول جرعة من قاعدة البيانات (default '08:00:00' if not set securely)
        freq = med.frequency_per_day if med.frequency_per_day > 0 else 1
        hours_between = 24 / freq
        # first_dose_time is a datetime.time object
        base_hour = med.first_dose_time.hour if med.first_dose_time else 8
        base_minute = med.first_dose_time.minute if med.first_dose_time else 0

        for i in range(freq):
            total_hours = base_hour + (i * hours_between)
            dose_hour = int(total_hours) % 24
            dose_minute = int(((total_hours % 1) * 60) + base_minute)
            if dose_minute >= 60:
                dose_hour = (dose_hour + 1) % 24
                dose_minute -= 60
                
            dose_time_today = now.replace(
                hour=dose_hour,
                minute=dose_minute,
                second=0,
                microsecond=0
            )

            # إرسال تذكير إذا كان الموعد خلال 5 دقائق القادمة (لأن السكربت يعمل كل 5 دقائق) لا نكرر الإرسال
            # نستخدم (now_exact) للوقت الحالي، ونسمح بفارق سالب صغير (-1) لتجاوز أي تأخير بالملي ثانية أثناء تشغيل الخادم
            diff_minutes = (dose_time_today - now).total_seconds() / 60
            if -1 <= diff_minutes < 5:
                dose_label = dose_time_today.strftime("%I:%M %p")
                send_medication_reminder_task.delay(
                    patient_name=patient_name,
                    patient_email=patient_email,
                    medication_name=med.medication_name,
                    dosage=med.dosage,
                    dose_time=dose_label
                )
                reminders_sent += 1

    return f"تم فحص الأدوية وإرسال {reminders_sent} تذكير(ات) بنجاح."