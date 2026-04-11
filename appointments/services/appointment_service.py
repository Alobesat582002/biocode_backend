from appointments.repositories.appointment_repository import AppointmentRepository

class AppointmentService:
    @staticmethod
    def request_appointment(user, validated_data):
        # 1. حماية: التأكد أن من يطلب الموعد هو مريض وليس طبيباً
        if user.role != 'PATIENT':
            raise ValueError("غير مصرح لك. فقط المرضى يمكنهم طلب مواعيد.")
        
        doctor = validated_data['doctor']
        
        # 2. حماية: التأكد أن الـ ID المرسل للطبيب يعود لطبيب فعلاً وليس لمريض آخر
        if doctor.role != 'DOCTOR':
            raise ValueError("المستخدم الذي تحاول الحجز لديه ليس طبيباً.")

        # 3. إرسال البيانات للمستودع لحفظها
        return AppointmentRepository.create_appointment(
            patient=user,
            doctor=doctor,
            date=validated_data['date'],
            reason=validated_data['reason']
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
        return AppointmentRepository.update_status(appointment, new_status)
    

    @staticmethod
    def get_appointments_for_patient(user):
        # حماية: التأكد أن من يستعرض القائمة هو مريض
        if user.role != 'PATIENT':
            raise ValueError("غير مصرح لك. فقط المرضى يمكنهم استعراض هذه القائمة.")
            
        return AppointmentRepository.get_patient_appointments(user)