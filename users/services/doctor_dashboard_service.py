from django.db.models import Avg
from appointments.models import Appointment
from medical_logs.models import MedicalRecord
from community.models import DoctorReview

class DoctorDashboardService:
    @staticmethod
    def get_statistics(doctor):
        """
        تقوم هذه الدالة بتجميع كل الإحصائيات الخاصة بالطبيب 
        من جداول المواعيد، السجلات الطبية، والتقييمات.
        """
        # 1. إحصائيات المواعيد
        appointments = Appointment.objects.filter(doctor=doctor)
        total_appointments = appointments.count()
        pending_appointments = appointments.filter(status='PENDING').count()

       
        total_patients = MedicalRecord.objects.filter(doctor=doctor).values('patient').distinct().count()

       
        reviews_data = DoctorReview.objects.filter(doctor=doctor).aggregate(average_rating=Avg('rating'))
        avg_rating = reviews_data['average_rating']
        
        
        avg_rating = round(avg_rating, 1) if avg_rating is not None else 0.0

        return {
            "doctor_name": doctor.username,
            "total_patients": total_patients,
            "total_appointments": total_appointments,
            "pending_appointments": pending_appointments,
            "average_rating": avg_rating
        }