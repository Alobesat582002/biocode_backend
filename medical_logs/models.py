from django.db import models
from users.models import User
from appointments.models import Appointment

class MedicalRecord(models.Model):
    """
    جدول السجل الطبي: يوثق زيارة المريض والتشخيص اللي كتبه الدكتور.
    """
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='medical_records')
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_records')
    appointment = models.OneToOneField(Appointment, on_delete=models.SET_NULL, null=True, blank=True)
    
    diagnosis = models.TextField(help_text="التشخيص الطبي الدقيق")
    symptoms_noted = models.TextField(help_text="الأعراض التي لاحظها الطبيب")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Record: {self.patient.username} - by Dr. {self.doctor.username}"

class Medication(models.Model):
    """
    جدول الأدوية: مرتبط بالسجل الطبي، وهو الأساس للتقويم الذكي (Smart Calendar) لاحقاً.
    """
    record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE, related_name='medications')
    medication_name = models.CharField(max_length=255, help_text="اسم الدواء")
    dosage = models.CharField(max_length=100, help_text="الجرعة (مثال: 500mg حبة واحدة)")
   
    frequency_per_day = models.IntegerField(help_text="عدد المرات في اليوم (مثال: 2 يعني كل 12 ساعة)") 
    first_dose_time = models.TimeField(default='08:00:00', help_text="وقت بدء أول جرعة")
    start_date = models.DateField(help_text="تاريخ بداية الدواء")
    end_date = models.DateField(help_text="تاريخ نهاية الدواء")
    last_reminder_sent_for = models.DateTimeField(
        null=True,
        blank=True,
        help_text="آخر موعد جرعة تم إرسال تذكير له"
        
    )

    def __str__(self):
        return f"{self.medication_name} - {self.dosage}"
