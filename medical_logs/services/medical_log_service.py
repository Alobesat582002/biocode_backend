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
        medications_data = data.get('medications', [])
        for med in medications_data:
            Medication.objects.create(
                record=record,
                medication_name=med.get('medication_name'),
                dosage=med.get('dosage'),
                frequency_per_day=med.get('frequency_per_day'),
                start_date=med.get('start_date'),
                end_date=med.get('end_date')
            )
            
        return record