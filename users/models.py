from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from datetime import timedelta

class User(AbstractUser):
    
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('DOCTOR', 'Doctor'),
        ('PATIENT', 'Patient'),
    )
    
    # حقل تحديد الصلاحية (الافتراضي هو مريض)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='PATIENT')
    
    
    email = models.EmailField(unique=True) 
    
   
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.username} - {self.role}"
    


    # جدول الملف الصحي للمريض
class PatientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    # البيانات المطلوبة لخوارزمية KNN
    chronic_disease = models.CharField(max_length=100, help_text="نوع المرض المزمن") 
    latitude = models.FloatField(null=True, blank=True, help_text="خط العرض لموقع المريض")
    longitude = models.FloatField(null=True, blank=True, help_text="خط الطول لموقع المريض")
    profile_picture = models.URLField(max_length=500, null=True, blank=True)
    
    def __str__(self):
        return f"ملف المريض: {self.user.username}"

# جدول الملف المهني للطبيب
class DoctorProfile(models.Model):
 
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor_profile')
    # البيانات الأساسية لعيادة الطبيب وخوارزمية KNN
    specialization = models.CharField(max_length=100, help_text="التخصص الطبي")
    clinic_latitude = models.FloatField(null=True, blank=True, help_text="خط العرض لموقع العيادة")
    clinic_longitude = models.FloatField(null=True, blank=True, help_text="خط الطول لموقع العيادة")
    license_number = models.CharField(max_length=50, help_text="رقم ترخيص مزاولة المهنة")
    profile_picture = models.URLField(max_length=500, null=True, blank=True)
    certificate = models.URLField(max_length=500, null=True, blank=True)

    # ── حقول إدارة العيادة الجديدة ────────────────────────────────
    clinic_name = models.CharField(max_length=200, blank=True, null=True, help_text="اسم العيادة")
    clinic_address = models.CharField(max_length=500, blank=True, null=True, help_text="عنوان العيادة النصي")
    clinic_description = models.TextField(blank=True, null=True, help_text="وصف العيادة وخبرة الطبيب")
    clinic_services = models.TextField(blank=True, null=True, help_text="الخدمات المقدمة (مفصولة بفاصلة)")
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, help_text="رسوم الكشف بالدينار")

    def __str__(self):
        return f"ملف الطبيب: {self.user.username}"
    

class OTPRecord(models.Model):
    """
    جدول لحفظ رموز التحقق (OTP) الخاصة باسترجاع كلمة المرور.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='otp_records')
    otp_code = models.CharField(max_length=6, help_text="رمز التحقق المكون من 6 أرقام")
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False, help_text="هل تم استخدام هذا الرمز مسبقاً؟")

    def is_valid(self):
        """
        دالة ذكية تتأكد أن الكود صالح (لم يتم استخدامه، ولم يمر عليه أكثر من 10 دقائق)
        """
        expiration_time = self.created_at + timedelta(minutes=10)
        return timezone.now() <= expiration_time and not self.is_used

    def __str__(self):
        return f"OTP for {self.user.email} - {'Used' if self.is_used else 'Active'}"


class PendingRegistration(models.Model):
    """
    جدول مؤقت لحفظ بيانات التسجيل حتى يتم تأكيد الإيميل بكود OTP.
    بعد التحقق الناجح، يُنشأ المستخدم الفعلي ويُحذف هذا السجل.
    """
    username = models.CharField(max_length=150)
    email = models.EmailField()
    password_hash = models.CharField(max_length=255, help_text="كلمة المرور مشفرة")
    role = models.CharField(max_length=10, choices=User.ROLE_CHOICES, default='PATIENT')
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    otp_code = models.CharField(max_length=6, help_text="رمز التحقق المكون من 6 أرقام")
    created_at = models.DateTimeField(auto_now_add=True)

    def is_valid(self):
        """التحقق من أن الكود لم تنتهِ صلاحيته (10 دقائق)"""
        expiration_time = self.created_at + timedelta(minutes=10)
        return timezone.now() <= expiration_time

    def __str__(self):
        return f"Pending registration: {self.email} - {self.username}"

    class Meta:
        ordering = ['-created_at']


class Notification(models.Model):
    """
    جدول لتخزين الإشعارات الداخلية للمستخدمين.
    """
    NOTIFICATION_TYPES = (
        ('APPOINTMENT', 'موعد'),
        ('MEDICATION', 'موعد دواء'),
        ('PRESCRIPTION', 'وصفة طبية'),
        ('SYSTEM', 'نظام'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=255, help_text="عنوان الإشعار")
    message = models.TextField(help_text="تفاصيل الإشعار")
    notification_type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES, default='SYSTEM')
    is_read = models.BooleanField(default=False, help_text="هل قام المستخدم بقراءته؟")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Notification specifically for {self.user.username} - {self.title}"