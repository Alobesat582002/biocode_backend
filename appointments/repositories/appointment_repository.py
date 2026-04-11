from appointments.models import Appointment

class AppointmentRepository:
    @staticmethod
    def create_appointment(patient, doctor, date, reason):
     
        return Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            date=date,
            reason=reason,
            status='PENDING'
        )
    
    @staticmethod
    def get_doctor_appointments(doctor):
        # جلب مواعيد طبيب معين وترتيبها من الأقرب للأبعد
        return Appointment.objects.filter(doctor=doctor).order_by('date')
    
    @staticmethod
    def get_appointment_by_id(appointment_id):
        try:
            return Appointment.objects.get(id=appointment_id)
        except Appointment.DoesNotExist:
            return None

    @staticmethod
    def update_status(appointment, new_status):
        appointment.status = new_status
        appointment.save()
        return appointment
    

    @staticmethod
    def get_patient_appointments(patient):
        # جلب مواعيد مريض معين وترتيبها من الأحدث للأقدم
        return Appointment.objects.filter(patient=patient).order_by('-date')