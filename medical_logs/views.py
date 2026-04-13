from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .services.medical_log_service import MedicalLogService
from .services.calendar_service import CalendarService
from .models import MedicalRecord  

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
                "medications": [{"name": m.medication_name, "dosage": m.dosage, "duration": (m.end_date - m.start_date).days} for m in medications]
            })
        return Response({"medical_history": history_data}, status=status.HTTP_200_OK)