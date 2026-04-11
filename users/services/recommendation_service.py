from users.models import User
from .distance_service import DistanceService

class RecommendationService:
    @staticmethod
    def get_k_nearest_doctors(patient_lat, patient_lon, specialty, k=3):
        """
        خوارزمية KNN لاقتراح أقرب وأفضل الأطباء بناءً على التخصص والمسافة.
        """
        # 1. الفرز: جلب جميع الأطباء الذين يطابقون التخصص المطلوب
        
        doctors = User.objects.filter(
            role='DOCTOR', 
            doctor_profile__specialization__icontains=specialty
        )

        recommendations = []

        # 2. القياس: حساب المسافة لكل طبيب
        for doctor in doctors:
            profile = doctor.doctor_profile
            
            # التأكد من أن الطبيب لديه إحداثيات مسجلة
            if profile.clinic_latitude and profile.clinic_longitude:
                try:
                    distance = DistanceService.calculate_haversine_distance(
                        patient_lat, patient_lon,
                        profile.clinic_latitude, profile.clinic_longitude
                    )
                    
                    recommendations.append({
                        "doctor_id": doctor.id,
                        "doctor_name": doctor.username,
                        "specialty": profile.specialization,
                        "distance_km": distance,
                        # "rating": 5.0  # سيتم ربط التقييم الفعلي لاحقاً من المدونة المجتمعية
                    })
                except ValueError:
                    # تخطي الطبيب إذا كانت إحداثياته غير صالحة حسابياً
                    continue

       
        
        recommendations.sort(key=lambda x: x['distance_km'])

        # 4. الاختيار: إرجاع أول K أطباء فقط
        return recommendations[:k]