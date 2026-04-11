from ..models import DoctorReview
from users.models import User

class DoctorReviewService:
    @staticmethod
    def add_review(patient, doctor_id, rating, comment=""):
        """
        تقوم هذه الدالة بإضافة تقييم للطبيب بعد التأكد من صحة البيانات
        ومن عدم قيام المريض بتقييم نفس الطبيب مسبقاً.
        """
        
        try:
            doctor = User.objects.get(id=doctor_id, role='DOCTOR')
        except User.DoesNotExist:
            raise ValueError("الطبيب غير موجود في النظام.")

        
        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                raise ValueError("يجب أن يكون التقييم رقماً بين 1 و 5.")
        except ValueError:
             raise ValueError("قيمة التقييم غير صالحة.")

        
        if DoctorReview.objects.filter(patient=patient, doctor=doctor).exists():
            raise ValueError("لقد قمت بتقييم هذا الطبيب مسبقاً.")

        
        review = DoctorReview.objects.create(
            patient=patient,
            doctor=doctor,
            rating=rating,
            comment=comment
        )
        return review