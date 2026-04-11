from django.urls import path
from .views import SymptomAnalyzerAPIView ,SmartRecommendationAPIView ,MedicalChatbotAPIView

urlpatterns = [
    path('analyze-symptoms/', SymptomAnalyzerAPIView.as_view(), name='analyze_symptoms'),
    path('smart-recommendation/', SmartRecommendationAPIView.as_view(), name='smart_recommendation'),
    path('chatbot/', MedicalChatbotAPIView.as_view(), name='medical_chatbot'),
]