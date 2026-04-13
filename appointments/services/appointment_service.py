from appointments.repositories.appointment_repository import AppointmentRepository
from users.services.notification_service import NotificationService

class AppointmentService:
    @staticmethod
    def request_appointment(user, validated_data):
        from users.models import User
        import datetime
        from django.utils import timezone
        
        # 1. حماية: التأكد أن من يطلب الموعد هو مريض وليس طبيباً
        if user.role != 'PATIENT':
            raise ValueError("غير مصرح لك. فقط المرضى يمكنهم طلب مواعيد.")
        
        try:
            doctor = User.objects.get(id=validated_data['doctor_id'])
        except User.DoesNotExist:
            raise ValueError("الطبيب الذي تحاول الحجز لديه غير موجود.")
        
        # 2. حماية: التأكد أن الـ ID المرسل للطبيب يعود لطبيب فعلاً وليس لمريض آخر
        if doctor.role != 'DOCTOR':
            raise ValueError("المستخدم الذي تحاول الحجز لديه ليس طبيباً.")

        # دمج التاريخ والوقت
        combined_dt = datetime.datetime.combine(validated_data['date'], validated_data['time'])
        aware_dt = timezone.make_aware(combined_dt)

        # 3. إرسال البيانات للمستودع لحفظها
        return AppointmentRepository.create_appointment(
            patient=user,
            doctor=doctor,
            date=aware_dt,
            reason=validated_data.get('notes', 'لا توجد تفاصيل إضافية')
        )
    
    @staticmethod
    def get_appointments_for_doctor(user):
        # حماية: التأكد أن من يستعرض القائمة هو طبيب
        if user.role != 'DOCTOR':
            raise ValueError("غير مصرح لك. فقط الأطباء يمكنهم استعراض هذه القائمة.")
            
        return AppointmentRepository.get_doctor_appointments(user)
    

    @staticmethod
    def update_appointment_status(user, appointment_id, new_status):
        # 1. التأكد أن المستخدم طبيب
        if user.role != 'DOCTOR':
            raise ValueError("غير مصرح لك. فقط الأطباء يمكنهم تعديل حالة الموعد.")

        # 2. جلب الموعد
        appointment = AppointmentRepository.get_appointment_by_id(appointment_id)
        if not appointment:
            raise ValueError("الموعد غير موجود.")

        # 3. حماية أمنية: التأكد أن الموعد يخص هذا الطبيب حصراً
        if appointment.doctor != user:
            raise ValueError("لا يمكنك تعديل حالة موعد لا يخصك.")

        # 4. التأكد من أن الحالة المرسلة صحيحة
        valid_statuses = ['ACCEPTED', 'REJECTED', 'COMPLETED']
        if new_status not in valid_statuses:
            raise ValueError("حالة الموعد غير صالحة.")

        # 5. التحديث الفعلي
        updated_appointment = AppointmentRepository.update_status(appointment, new_status)
        
        # 6. إرسال إشعار للمريض
        status_ar = {
            'ACCEPTED': 'الموافقة على',
            'REJECTED': 'رفض',
            'COMPLETED': 'إتمام'
        }.get(new_status, new_status)
        
        doctor_name = user.get_full_name() or user.username
        NotificationService.send_notification(
            user=appointment.patient,
            title=f"تحديث حالة موعدك",
            message=f"تم {status_ar} موعدك مع د. {doctor_name}.",
            notification_type='APPOINTMENT'
        )
        
        return updated_appointment
    

    @staticmethod
    def get_appointments_for_patient(user):
        # حماية: التأكد أن من يستعرض القائمة هو مريض
        if user.role != 'PATIENT':
            raise ValueError("غير مصرح لك. فقط المرضى يمكنهم استعراض هذه القائمة.")
            
        return AppointmentRepository.get_patient_appointments(user)