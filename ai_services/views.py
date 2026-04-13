from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .services.gemini_service import GeminiMedicalService
from users.services.recommendation_service import RecommendationService

class SymptomAnalyzerAPIView(APIView):
    # يُفضل أن يكون المستخدم مسجلاً (مريضاً) لاستخدام الميزة
    permission_classes = [IsAuthenticated]

    def post(self, request):
        symptoms = request.data.get('symptoms')
        
        if not symptoms:
            return Response({"error": "يرجى كتابة الأعراض التي تعاني منها."}, status=status.HTTP_400_BAD_REQUEST)
            
        # إرسال الأعراض للخدمة الذكية
        ai_data = GeminiMedicalService.analyze_symptoms_for_specialty(symptoms)
        
        return Response({
            "message": "تم تحليل الأعراض بنجاح.",
            "recommended_specialty": ai_data.get("recommended_specialty"),
            "analysis": ai_data.get("analysis")
        }, status=status.HTTP_200_OK)
    
class SmartRecommendationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        # 1. حماية: التأكد أن المستخدم مريض
        if user.role != 'PATIENT':
            return Response({"error": "فقط المرضى يمكنهم استخدام ميزة الاقتراح الذكي."}, status=status.HTTP_403_FORBIDDEN)

        # 2. التأكد من إرسال الأعراض
        symptoms = request.data.get('symptoms')
        if not symptoms:
            return Response({"error": "يرجى كتابة الأعراض التي تعاني منها."}, status=status.HTTP_400_BAD_REQUEST)

        # 3. جلب موقع المريض الجغرافي من ملفه الطبي
        try:
            patient_profile = user.patient_profile
            patient_lat = patient_profile.latitude
            patient_lon = patient_profile.longitude
            
            if not patient_lat or not patient_lon:
                return Response({"error": "الموقع الجغرافي غير متوفر. يرجى تحديث ملفك الطبي بموقعك أولاً."}, status=status.HTTP_400_BAD_REQUEST)
        except Exception:
            return Response({"error": "ملفك الطبي غير مكتمل. يرجى إكمال بياناتك."}, status=status.HTTP_400_BAD_REQUEST)

        # 4. الذكاء الاصطناعي: تحليل الأعراض لمعرفة التخصص
        ai_data = GeminiMedicalService.analyze_symptoms_for_specialty(symptoms)
        recommended_specialty = ai_data.get("recommended_specialty", "طب عام")

        # 5. خوارزمية KNN: جلب أقرب الأطباء بناءً على التخصص والمسافة
        recommended_doctors = RecommendationService.get_k_nearest_doctors(
            patient_lat=patient_lat,
            patient_lon=patient_lon,
            specialty=recommended_specialty,
            k=3 # طلبنا أقرب 3 أطباء فقط
        )

        # 6. إرجاع النتيجة النهائية المتكاملة
        return Response({
            "message": "تم تحليل الأعراض واقتراح الأطباء بنجاح.",
            "ai_analysis": {
                "symptoms_received": symptoms,
                "suggested_specialty": recommended_specialty
            },
            "recommended_doctors": recommended_doctors
        }, status=status.HTTP_200_OK)
    

class MedicalChatbotAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user_message = request.data.get('message')
        
        if not user_message:
            return Response({"error": "يرجى كتابة رسالة."}, status=status.HTTP_400_BAD_REQUEST)

        # إرسال الرسالة للخدمة للحصول على الرد من Gemini
        bot_response = GeminiMedicalService.medical_chatbot_response(user_message)
        
        return Response({
            "message": "تم استلام الرد بنجاح.",
            "bot_response": bot_response
        }, status=status.HTTP_200_OK)


class RecommendDoctorsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        if user.role != 'PATIENT':
            return Response({"error": "فقط المرضى يمكنهم تصفح الأطباء المقترحين."}, status=status.HTTP_403_FORBIDDEN)

        specialty = request.query_params.get('specialty', '')
        patient_lat = None
        patient_lon = None

        try:
            if hasattr(user, 'patient_profile'):
                patient_profile = user.patient_profile
                patient_lat = patient_profile.latitude
                patient_lon = patient_profile.longitude
        except Exception:
            pass  # It's fine if the profile or coordinates don't exist yet

        try:
            recommended_doctors = RecommendationService.get_k_nearest_doctors(
                patient_lat=patient_lat,
                patient_lon=patient_lon,
                specialty=specialty,
                k=20 
            )
            return Response({
                "message": "تم استرجاع الأطباء بنجاح.",
                "doctors": recommended_doctors
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)