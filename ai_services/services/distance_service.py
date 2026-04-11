import math

class DistanceService:
    @staticmethod
    def calculate_haversine_distance(lat1, lon1, lat2, lon2):
        """
        تقوم هذه الدالة بحساب المسافة الجغرافية المباشرة بالكيلومترات 
        بين نقطتين على سطح الأرض باستخدام معادلة هافرسين.
        """
        # نصف قطر الأرض التقريبي بالكيلومترات
        R = 6371.0

        # تحويل الإحداثيات من درجات (Degrees) إلى راديان (Radians)
        lat1_rad = math.radians(lat1)
        lon1_rad = math.radians(lon1)
        lat2_rad = math.radians(lat2)
        lon2_rad = math.radians(lon2)

        # حساب فرق المسافة بين النقطتين
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad

        # تطبيق معادلة هافرسين الرياضية
        a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        # المسافة النهائية بالكيلومترات
        distance = R * c
        
        return round(distance, 2) 