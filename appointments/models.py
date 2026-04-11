from django.db import models
from django.conf import settings

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'قيد الانتظار'),
        ('ACCEPTED', 'تم القبول'),
        ('REJECTED', 'تم الرفض'),
        ('COMPLETED', 'اكتملت الزيارة'),
    ]

    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='patient_appointments')
    doctor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doctor_appointments')
    date = models.DateTimeField(help_text="موعد الزيارة")
    reason = models.TextField(help_text="سبب المراجعة")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"موعد: {self.patient.username} مع د. {self.doctor.username}"