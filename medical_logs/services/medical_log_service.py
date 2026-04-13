from ..models import MedicalRecord, Medication
from django.db import transaction

class MedicalLogService:
    @staticmethod
    @transaction.atomic
    def create_record_with_medications(doctor, data):
        """
        هذه الدالة تستقبل بيانات السجل والأدوية وتنشئهم معاً.
        استخدمنا @transaction.atomic لضمان أنه إذا فشل حفظ دواء معين،
        يتم التراجع عن كل العملية ولا يتم حفظ سجل ناقص.
        """
        # 1. إنشاء السجل الطبي الأساسي
        record = MedicalRecord.objects.create(
            doctor=doctor,
            patient_id=data.get('patient_id'),
            appointment_id=data.get('appointment_id'), # اختياري
            diagnosis=data.get('diagnosis', ''),
            symptoms_noted=data.get('symptoms_noted', '')
        )

        # 2. استخراج الأدوية (إن وجدت) وحفظها وربطها بالسجل
        import datetime
        from django.utils import timezone
        today = timezone.now().date()

        medications_data = data.get('medications', [])
        for med in medications_data:
            # محاولة تحويل frequency (نصي) إلى integer (frequency_per_day) بقراءة الأرقام
            freq_str = str(med.get('frequency', '')).strip()
            freq_int = 1 # افتراضي
            import re
            numbers = re.findall(r'\d+', freq_str)
            if numbers:
                freq_int = int(numbers[0])
            elif 'twice' in freq_str.lower() or 'مرتين' in freq_str:
                freq_int = 2
            elif 'three' in freq_str.lower() or 'ثلاث' in freq_str:
                freq_int = 3

            Medication.objects.create(
                record=record,
                medication_name=med.get('name', 'Unknown'),
                dosage=med.get('dosage', ''),
                frequency_per_day=freq_int,
                start_date=today,
                end_date=today + datetime.timedelta(days=int(med.get('duration_days', 1)))
            )
            
        return record