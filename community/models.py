from django.db import models
from users.models import User

class Post(models.Model):
    """
    جدول المنشورات: يتيح للمرضى مشاركة تجاربهم ونصائحهم على حائط عام (المدونة المجتمعية).
    """
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField(help_text="محتوى المنشور أو التجربة")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Post by {self.author.username} at {self.created_at.strftime('%Y-%m-%d')}"

class DoctorReview(models.Model):
    """
    جدول التقييمات: يتيح للمريض تقييم الطبيب بعد زيارته من 1 إلى 5 نجوم.
    """
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='given_reviews')
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_reviews')
    
    # حقل التقييم محصور بين 1 و 5 فقط
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]
    rating = models.IntegerField(choices=RATING_CHOICES, help_text="التقييم من 1 إلى 5")
    
    comment = models.TextField(blank=True, null=True, help_text="تعليق المريض على الطبيب (اختياري)")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # قيد (Constraint) لمنع المريض من تقييم نفس الطبيب أكثر من مرة واحدة
        unique_together = ('patient', 'doctor')

    def __str__(self):
        return f"Review for Dr. {self.doctor.username} by {self.patient.username} ({self.rating} Stars)"