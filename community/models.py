from django.db import models
from users.models import User

class Post(models.Model):
    """
    جدول المنشورات: يتيح للمرضى مشاركة تجاربهم ونصائحهم على حائط عام (المدونة المجتمعية).
    """
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField(help_text="محتوى المنشور")
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Post by {self.author.username} at {self.created_at.strftime('%Y-%m-%d')}"


class PostImage(models.Model):
    """صور المنشور — يدعم رفع أكثر من صورة لكل منشور عبر Cloudinary."""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images')
    image_url = models.URLField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for Post #{self.post.id}"


class DirectMessage(models.Model):
    """رسائل خاصة بين مستخدمين."""
    sender   = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    content  = models.TextField()
    is_read  = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"DM from {self.sender.username} to {self.receiver.username}"


class Comment(models.Model):
    """
    تعليقات المنشورات: يستطيع أي مستخدم (مريض أو طبيب) التعليق على أي منشور.
    """
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField(help_text="نص التعليق")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Comment by {self.author.username} on Post #{self.post.id}"


class Like(models.Model):
    """
    إعجابات المنشورات: كل مستخدم يمكنه الإعجاب بمنشور مرة واحدة فقط.
    """
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('post', 'user')  # منع الإعجاب المزدوج

    def __str__(self):
        return f"{self.user.username} likes Post #{self.post.id}"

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