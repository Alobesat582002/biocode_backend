from ..models import MedicalRecord, Medication
from django.db import transaction
from users.services.notification_service import NotificationService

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

            # تحويل توقيت الجرعة الأولى
            start_time_str = str(med.get('start_time', '08:00')).strip()
            if not start_time_str:
                start_time_str = '08:00'
            if len(start_time_str) > 5:
                # in case it arrives as '08:00:00'
                start_time_str = start_time_str[:5]

            Medication.objects.create(
                record=record,
                medication_name=med.get('name', 'Unknown'),
                dosage=med.get('dosage', ''),
                frequency_per_day=freq_int,
                first_dose_time=start_time_str,
                start_date=today,
                end_date=today + datetime.timedelta(days=int(med.get('duration_days', 1)))
            )
            
        # إرسال إشعار داخلي للمريض عبر NotificationService
        doctor_name = doctor.get_full_name() or doctor.username
        NotificationService.send_notification(
            user=record.patient,
            title="وصفة طبية جديدة",
            message=f"قام د. {doctor_name} بصرف أدوية أو وصفة طبية جديدة لك.",
            notification_type='PRESCRIPTION'
        )

        return record

    @staticmethod
    @transaction.atomic
    def update_record_with_medications(record, doctor, data):
        """
        تقوم بتحديث السجل بناءً على المعطيات الجديدة، ومسح الأدوية السابقة ثم إنشاء الجديدة
        لضمان سلاسة ومرونة التعديل دون تشابك.
        """
        if record.doctor != doctor:
            raise Exception("غير مصرح لك بتعديل سجل طبي لطبيب آخر.")

        # 1. تحديث بيانات السجل الطبي
        record.diagnosis = data.get('diagnosis', record.diagnosis)
        record.symptoms_noted = data.get('symptoms_noted', record.symptoms_noted)
        record.save()

        # 2. حذف الأدوية الحالية التابعة للسجل
        record.medications.all().delete()

        # 3. استخراج وإعادة إنشاء الأدوية الجديدة
        import datetime
        from django.utils import timezone
        today = timezone.now().date()

        medications_data = data.get('medications', [])
        for med in medications_data:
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

            # تحويل توقيت الجرعة الأولى
            start_time_str = str(med.get('start_time', '08:00')).strip()
            if not start_time_str:
                start_time_str = '08:00'
            if len(start_time_str) > 5:
                # in case it arrives as '08:00:00'
                start_time_str = start_time_str[:5]

            Medication.objects.create(
                record=record,
                medication_name=med.get('name', 'Unknown'),
                dosage=med.get('dosage', ''),
                frequency_per_day=freq_int,
                first_dose_time=start_time_str,
                start_date=today,
                end_date=today + datetime.timedelta(days=int(med.get('duration_days', 1)))
            )
            
        # إرسال إشعار داخلي للمريض عند التعديل
        doctor_name = record.doctor.get_full_name() or record.doctor.username
        NotificationService.send_notification(
            user=record.patient,
            title="تحديث على خطتك العلاجية",
            message=f"قام د. {doctor_name} بتعديل أدوية أو تشخيص خطتك العلاجية.",
            notification_type='PRESCRIPTION'
        )

        return record