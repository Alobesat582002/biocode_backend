from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import datetime, timedelta, time


REMINDER_LOOKAHEAD_MINUTES = 5
REMINDER_GRACE_MINUTES = 5
REMINDER_SENT_TOLERANCE_SECONDS = 1
REMINDER_TASK_EXPIRES_SECONDS = 10 * 60


def _local_datetime(date_value, time_value):
    dose_time = time_value or time(hour=8)
    local_tz = timezone.get_current_timezone()
    dose_datetime = datetime.combine(date_value, dose_time)

    if timezone.is_naive(dose_datetime):
        return timezone.make_aware(dose_datetime, local_tz)

    return timezone.localtime(dose_datetime, local_tz)


def _due_dose_times(medication, now):
    """
    Returns scheduled dose datetimes that are close enough to the current beat run.
    The schedule is anchored to the real first dose, then repeats every 24/frequency hours.
    """
    now = timezone.localtime(now)
    frequency = medication.frequency_per_day if medication.frequency_per_day and medication.frequency_per_day > 0 else 1
    dose_interval = timedelta(days=1) / frequency
    first_dose_at = _local_datetime(medication.start_date, medication.first_dose_time)
    treatment_ends_at = _local_datetime(medication.end_date, time.max)

    if now < first_dose_at - timedelta(minutes=REMINDER_LOOKAHEAD_MINUTES):
        candidate_indexes = [0]
    else:
        elapsed = now - first_dose_at
        current_index = max(elapsed // dose_interval, 0)
        candidate_indexes = range(max(current_index - 1, 0), current_index + 2)

    due_times = []
    for index in candidate_indexes:
        scheduled_at = (first_dose_at + (dose_interval * index)).replace(second=0, microsecond=0)
        if scheduled_at < first_dose_at or scheduled_at > treatment_ends_at:
            continue

        diff_minutes = (scheduled_at - now).total_seconds() / 60
        if -REMINDER_GRACE_MINUTES <= diff_minutes <= REMINDER_LOOKAHEAD_MINUTES:
            due_times.append(scheduled_at)

    return due_times


def _reminder_was_already_sent(medication, scheduled_at):
    sent_for = getattr(medication, 'last_reminder_sent_for', None)
    if not sent_for:
        return False

    sent_for = timezone.localtime(sent_for)
    return abs((sent_for - scheduled_at).total_seconds()) <= REMINDER_SENT_TOLERANCE_SECONDS


def _parse_scheduled_at(value):
    if not value:
        return None

    try:
        scheduled_at = datetime.fromisoformat(value)
    except (TypeError, ValueError):
        return None

    if timezone.is_naive(scheduled_at):
        scheduled_at = timezone.make_aware(scheduled_at, timezone.get_current_timezone())

    return timezone.localtime(scheduled_at)


@shared_task(name='medical_logs.send_medication_reminder_task')
def send_medication_reminder_task(
    patient_name=None,
    patient_email=None,
    medication_name=None,
    dosage=None,
    dose_time=None,
    medication_id=None,
    scheduled_at_iso=None,
    is_test=False,
):
    """
    وتقوم هذه المهمة بإرسال بريد إلكتروني HTML احترافي للمريض لتذكيره بموعد الدواء.
    يمكن استدعاؤها يدوياً (للاختبار) أو تلقائياً عبر Celery Beat.
    """
    if not is_test:
        if not medication_id or not scheduled_at_iso:
            return "تم تجاهل تذكير قديم بدون بيانات تحقق."

        scheduled_at = _parse_scheduled_at(scheduled_at_iso)
        if not scheduled_at:
            return "تم تجاهل تذكير بوقت جرعة غير صالح."

        now = timezone.localtime(timezone.now())
        if now - scheduled_at > timedelta(minutes=REMINDER_GRACE_MINUTES + 5):
            return "تم تجاهل تذكير قديم انتهت صلاحيته."

        try:
            from .models import Medication
            medication = Medication.objects.select_related('record__patient').get(id=medication_id)
        except Exception:
            return "تم تجاهل تذكير لدواء غير موجود."

        patient = medication.record.patient
        if not patient.email:
            return "تم تجاهل تذكير لمريض بدون بريد إلكتروني."

        patient_name = patient.get_full_name() or patient.username
        patient_email = patient.email
        medication_name = medication.medication_name
        dosage = medication.dosage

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
    - تُشغَّل تلقائياً كل 5 دقائق عبر Celery Beat
    - تفحص جميع الأدوية النشطة لجميع المرضى
    - ترسل التذكير إذا كانت الجرعة خلال 5 دقائق قادمة أو فاتت منذ أقل من 5 دقائق
    """
    from .models import Medication

    now = timezone.localtime(timezone.now())
    window_start_date = (now - timedelta(minutes=REMINDER_GRACE_MINUTES)).date()
    window_end_date = (now + timedelta(minutes=REMINDER_LOOKAHEAD_MINUTES)).date()
    reminders_sent = 0

    # جلب كل الأدوية التي قد تقع جرعتها داخل نافذة الفحص الحالية
    active_medications = Medication.objects.filter(
        start_date__lte=window_end_date,
        end_date__gte=window_start_date
    ).select_related('record__patient', 'record__doctor')

    for med in active_medications:
        patient = med.record.patient
        patient_email = patient.email
        patient_name = patient.get_full_name() or patient.username

        if not patient_email:
            continue

        for dose_time in _due_dose_times(med, now):
            if _reminder_was_already_sent(med, dose_time):
                continue

            dose_label = dose_time.strftime("%I:%M %p")
            send_medication_reminder_task.apply_async(
                kwargs={
                    'patient_name': patient_name,
                    'patient_email': patient_email,
                    'medication_name': med.medication_name,
                    'dosage': med.dosage,
                    'dose_time': dose_label,
                    'medication_id': med.id,
                    'scheduled_at_iso': dose_time.isoformat(),
                },
                expires=REMINDER_TASK_EXPIRES_SECONDS,
            )
            Medication.objects.filter(id=med.id).update(last_reminder_sent_for=dose_time)
            med.last_reminder_sent_for = dose_time
            reminders_sent += 1

    return f"تم فحص الأدوية وإرسال {reminders_sent} تذكير(ات) بنجاح."
