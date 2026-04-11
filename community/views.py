from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .services.review_service import DoctorReviewService
from .services.post_service import PostService

class AddDoctorReviewAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        # حماية: التأكد أن من يضيف التقييم هو مريض فقط
        if user.role != 'PATIENT':
             return Response({"error": "فقط المرضى يمكنهم إضافة تقييمات للأطباء."}, status=status.HTTP_403_FORBIDDEN)

        doctor_id = request.data.get('doctor_id')
        rating = request.data.get('rating')
        comment = request.data.get('comment', "")

        # التحقق من وجود الحقول الأساسية
        if not doctor_id or not rating:
            return Response({"error": "يرجى تحديد رقم الطبيب (doctor_id) والتقييم (rating)."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            
            review = DoctorReviewService.add_review(patient=user, doctor_id=doctor_id, rating=rating, comment=comment)
            
            return Response({
                "message": "تم إضافة تقييمك للطبيب بنجاح!",
                "review_id": review.id
            }, status=status.HTTP_201_CREATED)
            
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
             return Response({"error": f"حدث خطأ غير متوقع: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class CommunityPostAPIView(APIView):
    permission_classes = [IsAuthenticated]

    
    def get(self, request):
        posts = PostService.get_all_posts()
        
        posts_data = []
        for post in posts:
            author = post.author
            profile_pic_url = None
            
           
            try:
                if author.role == 'DOCTOR' and hasattr(author, 'doctor_profile') and author.doctor_profile.profile_picture:
                    profile_pic_url = author.doctor_profile.profile_picture.url
                elif author.role == 'PATIENT' and hasattr(author, 'patient_profile') and author.patient_profile.profile_picture:
                    profile_pic_url = author.patient_profile.profile_picture.url
            except Exception:
             
                pass

            posts_data.append({
                "id": post.id,
                "author_name": author.username,
                "author_role": author.role,
                "author_image": profile_pic_url, 
                "content": post.content,
                "created_at": post.created_at.strftime("%Y-%m-%d %H:%M")
            })
            
        return Response({"posts": posts_data}, status=status.HTTP_200_OK)

    # دالة POST لإضافة منشور جديد
    def post(self, request):
        content = request.data.get('content')
        
        try:
            post = PostService.create_post(user=request.user, content=content)
            return Response({
                "message": "تم نشر مشاركتك في المدونة بنجاح!",
                "post_id": post.id
            }, status=status.HTTP_201_CREATED)
            
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)