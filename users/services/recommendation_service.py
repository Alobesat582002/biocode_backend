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

        for doctor in doctors:
            profile = getattr(doctor, 'doctor_profile', None)
            if not profile: continue
            
            distance = 0.0
            
            # حساب المسافة فقط إذا كان المريض والطبيب لديهما إحداثيات صالحة
            if patient_lat and patient_lon and getattr(profile, 'clinic_latitude', None) and getattr(profile, 'clinic_longitude', None):
                try:
                    distance = DistanceService.calculate_haversine_distance(
                        patient_lat, patient_lon,
                        profile.clinic_latitude, profile.clinic_longitude
                    )
                except ValueError:
                    pass
                    
            recommendations.append({
                "id": doctor.id,
                "first_name": doctor.first_name,
                "last_name": doctor.last_name,
                "username": doctor.username,
                "specialty": getattr(profile, 'specialization', 'طب عام'),
                "clinic_address": getattr(profile, 'clinic_address', 'عنوان العيادة غير متوفر') or 'عنوان العيادة غير متوفر',
                "distance_km": round(distance, 2) if distance else None,
                "match_score": 95,  # KNN can dynamically adjust this later based on exact distance/match
            })

        # فرز الأطباء، الأقرب أولاً إن وُجدت المسافة
        recommendations.sort(key=lambda x: x['distance_km'] if x['distance_km'] is not None else float('inf'))

        # 4. الاختيار: إرجاع أول K أطباء فقط
        return recommendations[:k]