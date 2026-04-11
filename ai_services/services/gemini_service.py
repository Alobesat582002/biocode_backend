from google import genai
from google.genai import types
from django.conf import settings


class GeminiMedicalService:
    _client = None  # Cache للـ client

    @classmethod
    def _get_client(cls):
        """إنشاء client مرة وحدة فقط (Singleton)"""
        if cls._client is None:
            cls._client = genai.Client(api_key=settings.GEMINI_API_KEY)
        return cls._client

    @classmethod
    def _get_model_name(cls):
        try:
            client = cls._get_client()
            for m in client.models.list():
                if 'gemini' in m.name.lower():
                    return m.name
        except Exception as e:
            print(f"Error fetching models: {e}")
        return "gemini-2.0-flash"  # fallback

    @staticmethod
    def analyze_symptoms_for_specialty(symptoms_text: str) -> str:
        """
        تستقبل وصف أعراض المريض وترجع اسم التخصص الطبي المناسب
        ليُستخدم في خوارزمية KNN لاحقاً.
        """
        # تنظيف المدخلات
        symptoms_text = symptoms_text.strip()[:1000]

        client = GeminiMedicalService._get_client()
        model_name = GeminiMedicalService._get_model_name()

        prompt = f"""
أنت طبيب فرز طوارئ (Triage Doctor) محترف.
مهمتك الوحيدة هي قراءة أعراض المريض وتحديد التخصص الطبي الأنسب لحالته.

القواعد الصارمة:
1. لا تقدم تشخيصاً طبياً أو تصف أدوية.
2. الرد يجب أن يكون كلمة واحدة فقط أو مصطلحاً طبياً واحداً باللغة الإنجليزية يمثل التخصص.
   أمثلة: Cardiology, Neurology, Orthopedics, General Practice, Dermatology
3. لا تضف أي نصوص أخرى، ولا تحيات، ولا نقاط.

أعراض المريض: {symptoms_text}

التخصص المطلوب هو:
"""

        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            specialty = response.text.strip()
            return specialty

        except Exception as e:
            print(f"Gemini API Error (analyze_symptoms): {e}")
            return "General Practice"

    @staticmethod
    def medical_chatbot_response(user_message: str) -> str:
        """
        تستقبل رسالة المريض وترسلها إلى Gemini ليرد كمساعد طبي افتراضي.
        """
        # تنظيف المدخلات
        user_message = user_message.strip()[:2000]

        try:
            client = GeminiMedicalService._get_client()
            model_name = GeminiMedicalService._get_model_name()

            prompt = f"""
أنت مساعد طبي ذكي ضمن نظام 'BIO CODE'.
قم بالإجابة على سؤال المريض التالي بشكل احترافي ومختصر.
تنبيه هام: يجب أن توضح دائماً أنك ذكاء اصطناعي وأن نصيحتك لا تغني عن زيارة الطبيب الفعلي.

سؤال المريض: {user_message}
"""

            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            return response.text

        except Exception as e:
            print(f"Gemini API Error (chatbot): {e}")
            return "عذراً، أواجه مشكلة في معالجة طلبك حالياً. يرجى المحاولة لاحقاً."