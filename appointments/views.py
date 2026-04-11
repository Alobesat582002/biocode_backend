from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .serializers import (
    RequestAppointmentSerializer,
      AppointmentSerializer,
        UpdateAppointmentStatusSerializer ,
          PatientAppointmentSerializer
)
from .services.appointment_service import AppointmentService


class RequestAppointmentAPIView(APIView):
    # لا يمكن طلب موعد بدون توكن
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = RequestAppointmentSerializer(data=request.data)
        if serializer.is_valid():
            try:
                # نرسل المستخدم الحالي والبيانات للخدمة المركزية
                appointment = AppointmentService.request_appointment(request.user, serializer.validated_data)
                return Response({
                    "message": "تم إرسال طلب الموعد بنجاح، بانتظار موافقة الطبيب.",
                    "appointment_id": appointment.id
                }, status=status.HTTP_201_CREATED)
                
            except ValueError as e:
                # اصطياد أي خطأ منطقي (مثل: المستخدم ليس مريضاً)
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
                
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class DoctorAppointmentsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
           
            appointments = AppointmentService.get_appointments_for_doctor(request.user)
        
            serializer = AppointmentSerializer(appointments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
            
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_403_FORBIDDEN)   
        

class UpdateAppointmentStatusAPIView(APIView):
    permission_classes = [IsAuthenticated]

    
    def patch(self, request, appointment_id):
        serializer = UpdateAppointmentStatusSerializer(data=request.data)
        if serializer.is_valid():
            try:
                updated_appointment = AppointmentService.update_appointment_status(
                    request.user,
                    appointment_id,
                    serializer.validated_data['status']
                )
                return Response({
                    "message": f"تم تغيير حالة الموعد بنجاح إلى {updated_appointment.status}",
                    "appointment_id": updated_appointment.id
                }, status=status.HTTP_200_OK)
                
            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
                
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class PatientAppointmentsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            appointments = AppointmentService.get_appointments_for_patient(request.user)
            serializer = PatientAppointmentSerializer(appointments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
            
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_403_FORBIDDEN)