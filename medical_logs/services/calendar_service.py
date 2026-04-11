from datetime import datetime, timedelta
from ..models import Medication

class CalendarService:
    @staticmethod
    def generate_patient_calendar(patient):
        """
        هذه الدالة تجلب جميع أدوية المريض وتحولها إلى (أحداث - Events) 
        جاهزة للعرض في التقويم الذكي على الـ Frontend.
        """
        # جلب كل الأدوية المرتبطة بالسجلات الطبية الخاصة بهذا المريض
        medications = Medication.objects.filter(record__patient=patient)
        
        calendar_events = []

        for med in medications:
            # حساب الساعات بين كل جرعة وجرعة
            # مثلاً: إذا frequency_per_day = 2، إذن 24/2 = كل 12 ساعة
            hours_between_doses = 24 / med.frequency_per_day if med.frequency_per_day > 0 else 24

            # افتراض أن المريض يبدأ أخذ الدواء الساعة 8 صباحاً كجرعة أولى
            base_time = datetime.strptime("08:00:00", "%H:%M:%S").time()
            
            # إضافة بيانات الدواء الأساسية كـ Event لتسهيل عرضها
            calendar_events.append({
                "medication_id": med.id,
                "title": f"💊 {med.medication_name} ({med.dosage})",
                "start_date": med.start_date,
                "end_date": med.end_date,
                "frequency_per_day": med.frequency_per_day,
                "hours_between_doses": hours_between_doses,
                "first_dose_time": base_time.strftime("%H:%M"),
                "prescribed_by": med.record.doctor.username
            })

        return calendar_events