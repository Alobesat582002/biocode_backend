from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .services.medical_log_service import MedicalLogService
from .services.calendar_service import CalendarService
from .models import MedicalRecord, Medication
from .tasks import send_medication_reminder_task

class CreateMedicalRecordAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        
        if user.role != 'DOCTOR':
            return Response({"error": "غير مصرح. فقط الأطباء يمكنهم إضافة سجلات طبية."}, status=status.HTTP_403_FORBIDDEN)

        if not request.data.get('patient_id'):
            return Response({"error": "يجب تحديد رقم المريض (patient_id)."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            record = MedicalLogService.create_record_with_medications(doctor=user, data=request.data)
            return Response({
                "message": "تم حفظ السجل الطبي وخطة الأدوية بنجاح!",
                "record_id": record.id
            }, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response({"error": f"حدث خطأ أثناء الحفظ: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)
        

class PatientCalendarAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

       
        if user.role != 'PATIENT':
            return Response({"error": "غير مصرح. فقط المرضى يمكنهم استعراض التقويم الذكي."}, status=status.HTTP_403_FORBIDDEN)

        try:
           
            events = CalendarService.generate_patient_calendar(patient=user)
            
            return Response({
                "message": "تم جلب التقويم الذكي بنجاح",
                "total_active_medications": len(events),
                "calendar_events": events
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({"error": f"حدث خطأ أثناء جلب التقويم: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)



class ManageMedicalRecordAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, record_id, user):
        try:
            record = MedicalRecord.objects.get(id=record_id)
            if user.role == 'DOCTOR' and record.doctor != user:
                return None
            if user.role == 'PATIENT' and record.patient != user:
                return None
            return record
        except MedicalRecord.DoesNotExist:
            return None

    def get(self, request, record_id):
        record = self.get_object(record_id, request.user)
        if not record:
            return Response({"error": "سجل غير موجود أو غير مصرح الوصول إليه."}, status=status.HTTP_404_NOT_FOUND)

        data = {
            "record_id": record.id,
            "patient_id": record.patient_id,
            "patient_name": record.patient.username,
            "diagnosis": record.diagnosis,
            "symptoms_noted": record.symptoms_noted,
            "medications": [
                {
                    "name": m.medication_name,
                    "dosage": m.dosage,
                    "frequency": str(m.frequency_per_day),
                    "duration_days": str((m.end_date - m.start_date).days),
                    "start_time": m.first_dose_time.strftime('%H:%M') if m.first_dose_time else ''
                }
                for m in record.medications.all()
            ]
        }
        return Response(data, status=status.HTTP_200_OK)

    def put(self, request, record_id):
        user = request.user
        if user.role != 'DOCTOR':
            return Response({"error": "غير مصرح."}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(record_id, user)
        if not record:
            return Response({"error": "سجل غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        try:
            updated_record = MedicalLogService.update_record_with_medications(record=record, doctor=user, data=request.data)
            return Response({"message": "تم تحديث السجل الطبي بنجاح!"}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": f"حدث خطأ أثناء التحديث: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, record_id):
        user = request.user
        if user.role != 'DOCTOR':
            return Response({"error": "غير مصرح."}, status=status.HTTP_403_FORBIDDEN)
        
        record = self.get_object(record_id, user)
        if not record:
            return Response({"error": "سجل غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        record.delete()
        return Response({"message": "تم حذف السجل الطبي بنجاح."}, status=status.HTTP_200_OK)

class PatientMedicalHistoryAPIView(APIView):
    """واجهة لعرض السجلات: للمريض (ما أخذه) وللطبيب (ما صرفه)"""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role == 'PATIENT':
            records = MedicalRecord.objects.filter(patient=request.user).order_by('-created_at')
        elif request.user.role == 'DOCTOR':
            records = MedicalRecord.objects.filter(doctor=request.user).order_by('-created_at')
        else:
            return Response({"error": "غير مصرح."}, status=status.HTTP_403_FORBIDDEN)
        
        history_data = []
        for record in records:
            medications = record.medications.all()
            history_data.append({
                "record_id": record.id,
                "patient_name": record.patient.username,
                "doctor_name": record.doctor.username,
                "diagnosis": record.diagnosis,
                "symptoms": record.symptoms_noted,
                "date": record.created_at.strftime("%Y-%m-%d"),
                "medications": [
                    {
                        "name": m.medication_name, 
                        "dosage": m.dosage, 
                        "duration": (m.end_date - m.start_date).days,
                        "frequency": str(m.frequency_per_day),
                        "start_time": m.first_dose_time.strftime('%H:%M') if m.first_dose_time else ''
                    } 
                    for m in medications
                ]
            })
        return Response({"medical_history": history_data}, status=status.HTTP_200_OK)


class TestMedicationReminderAPIView(APIView):
    """
    Endpoint اختبار فوري: يرسل إيميل تذكير حقيقي للمريض الحالي
    باستخدام أول دواء نشط في خطته العلاجية.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        if user.role != 'PATIENT':
            return Response(
                {"error": "هذه الخاصية متاحة للمرضى فقط."},
                status=status.HTTP_403_FORBIDDEN
            )

        if not user.email:
            return Response(
                {"error": "لا يوجد إيميل مسجل في حسابك. يرجى إضافة إيميل في الملف الشخصي."},
                status=status.HTTP_400_BAD_REQUEST
            )

        from django.utils import timezone
        today = timezone.now().date()

        # جلب أول دواء نشط للمريض
        medication = Medication.objects.filter(
            record__patient=user,
            start_date__lte=today,
            end_date__gte=today
        ).select_related('record__patient').first()

        if not medication:
            return Response(
                {"error": "لا يوجد لديك أي دواء نشط حالياً. يجب أن يصف لك الطبيب دواءً أولاً."},
                status=status.HTTP_404_NOT_FOUND
            )

        patient_name = user.get_full_name() or user.username

        # استدعاء المهمة مباشرة (ليس .delay لأننا نريد انتظار النتيجة فوراً)
        result = send_medication_reminder_task(
            patient_name=patient_name,
            patient_email=user.email,
            medication_name=medication.medication_name,
            dosage=medication.dosage,
            dose_time="الآن (اختبار)"
        )

        if result and result.startswith("✅"):
            return Response({
                "success": True,
                "message": f"تم إرسال إيميل تذكير اختباري إلى {user.email}",
                "medication_tested": medication.medication_name,
                "task_result": result
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                "success": False,
                "message": "فشل إرسال الإيميل. تحقق من إعدادات SMTP.",
                "task_result": result
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)