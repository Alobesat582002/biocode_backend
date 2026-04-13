from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .services.review_service import DoctorReviewService
from .services.post_service import PostService
from .models import Post, PostImage, Comment, Like, DirectMessage
import cloudinary.uploader


# ─── Helpers ──────────────────────────────────────────────────────────────────

def _get_profile_pic(user):
    try:
        if user.role == 'DOCTOR' and hasattr(user, 'doctor_profile'):
            return user.doctor_profile.profile_picture or None
        elif user.role == 'PATIENT' and hasattr(user, 'patient_profile'):
            return user.patient_profile.profile_picture or None
    except Exception:
        pass
    return None


def _serialize_post(post, requesting_user):
    images = [img.image_url for img in post.images.all()]
    return {
        "id": post.id,
        "author_id": post.author.id,
        "author_name": post.author.username,
        "author_role": post.author.role,
        "author_image": _get_profile_pic(post.author),
        "content": post.content,
        "images": images,
        "created_at": post.created_at.strftime("%Y-%m-%d %H:%M"),
        "updated_at": post.updated_at.strftime("%Y-%m-%d %H:%M"),
        "likes_count": post.likes.count(),
        "liked_by_me": post.likes.filter(user=requesting_user).exists() if requesting_user else False,
        "comments_count": post.comments.count(),
        "is_mine": post.author == requesting_user,
    }


def _serialize_comment(comment):
    return {
        "id": comment.id,
        "author_id": comment.author.id,
        "author_name": comment.author.username,
        "author_role": comment.author.role,
        "author_image": _get_profile_pic(comment.author),
        "content": comment.content,
        "created_at": comment.created_at.strftime("%Y-%m-%d %H:%M"),
    }


def _serialize_dm(msg, current_user_id):
    return {
        "id": msg.id,
        "sender_id": msg.sender.id,
        "sender_name": msg.sender.username,
        "sender_role": msg.sender.role,
        "content": msg.content,
        "is_mine": msg.sender.id == current_user_id,
        "is_read": msg.is_read,
        "created_at": msg.created_at.strftime("%Y-%m-%d %H:%M"),
    }


# ─── Community Posts ───────────────────────────────────────────────────────────

class CommunityPostAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        posts = Post.objects.select_related('author').prefetch_related('images', 'likes', 'comments').order_by('-created_at')
        return Response({"posts": [_serialize_post(p, request.user) for p in posts]})

    def post(self, request):
        content = request.data.get('content', '').strip()
        if not content:
            return Response({"error": "المحتوى لا يمكن أن يكون فارغاً."}, status=status.HTTP_400_BAD_REQUEST)

        post = Post.objects.create(author=request.user, content=content)

        # Handle multiple image uploads
        images = request.FILES.getlist('images')
        for img_file in images:
            try:
                result = cloudinary.uploader.upload(img_file, folder="community_posts")
                PostImage.objects.create(post=post, image_url=result['secure_url'])
            except Exception:
                pass  # Skip failed images silently

        return Response({"post": _serialize_post(post, request.user)}, status=status.HTTP_201_CREATED)


class PostDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def _get_post_or_404(self, post_id):
        try:
            return Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return None

    def patch(self, request, post_id):
        """Edit post — author only."""
        post = self._get_post_or_404(post_id)
        if not post:
            return Response({"error": "المنشور غير موجود."}, status=status.HTTP_404_NOT_FOUND)
        if post.author != request.user:
            return Response({"error": "لا يمكنك تعديل منشور شخص آخر."}, status=status.HTTP_403_FORBIDDEN)

        content = request.data.get('content', '').strip()
        if not content:
            return Response({"error": "المحتوى لا يمكن أن يكون فارغاً."}, status=status.HTTP_400_BAD_REQUEST)

        post.content = content
        post.save()
        return Response({"post": _serialize_post(post, request.user)})

    def delete(self, request, post_id):
        """Delete post — author only."""
        post = self._get_post_or_404(post_id)
        if not post:
            return Response({"error": "المنشور غير موجود."}, status=status.HTTP_404_NOT_FOUND)
        if post.author != request.user:
            return Response({"error": "لا يمكنك حذف منشور شخص آخر."}, status=status.HTTP_403_FORBIDDEN)
        post.delete()
        return Response({"message": "تم حذف المنشور بنجاح."}, status=status.HTTP_200_OK)


# ─── Likes ────────────────────────────────────────────────────────────────────

class PostLikeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, post_id):
        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return Response({"error": "المنشور غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        like, created = Like.objects.get_or_create(post=post, user=request.user)
        if not created:
            like.delete()
            liked = False
        else:
            liked = True

        return Response({"liked": liked, "likes_count": post.likes.count()})


# ─── Comments ─────────────────────────────────────────────────────────────────

class PostCommentsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, post_id):
        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return Response({"error": "المنشور غير موجود."}, status=status.HTTP_404_NOT_FOUND)
        comments = post.comments.select_related('author').all()
        return Response({"comments": [_serialize_comment(c) for c in comments]})

    def post(self, request, post_id):
        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return Response({"error": "المنشور غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        content = request.data.get('content', '').strip()
        if not content:
            return Response({"error": "التعليق لا يمكن أن يكون فارغاً."}, status=status.HTTP_400_BAD_REQUEST)

        comment = Comment.objects.create(post=post, author=request.user, content=content)
        return Response({"comment": _serialize_comment(comment)}, status=status.HTTP_201_CREATED)


# ─── Public User Profile ───────────────────────────────────────────────────────

class PublicUserProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        from users.models import User
        try:
            target = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "المستخدم غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        data = {
            "id": target.id,
            "username": target.username,
            "role": target.role,
            "phone_number": target.phone_number,
            "profile_picture": _get_profile_pic(target),
        }

        if target.role == 'PATIENT' and hasattr(target, 'patient_profile'):
            p = target.patient_profile
            data["chronic_disease"] = p.chronic_disease
        elif target.role == 'DOCTOR' and hasattr(target, 'doctor_profile'):
            d = target.doctor_profile
            data["specialization"] = d.specialization
            data["license_number"] = d.license_number

        # Post count
        data["posts_count"] = target.posts.count()

        return Response(data)


# ─── Direct Messages ──────────────────────────────────────────────────────────

class ConversationsAPIView(APIView):
    """List all users the current user has chatted with."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from users.models import User
        me = request.user
        # Get distinct partners
        sent_to = DirectMessage.objects.filter(sender=me).values_list('receiver_id', flat=True).distinct()
        received_from = DirectMessage.objects.filter(receiver=me).values_list('sender_id', flat=True).distinct()
        partner_ids = set(list(sent_to) + list(received_from))

        conversations = []
        for uid in partner_ids:
            try:
                partner = User.objects.get(id=uid)
                last_msg = DirectMessage.objects.filter(
                    Q(sender=me, receiver=partner) | Q(sender=partner, receiver=me)
                ).last()
                unread = DirectMessage.objects.filter(sender=partner, receiver=me, is_read=False).count()
                conversations.append({
                    "user_id": partner.id,
                    "username": partner.username,
                    "role": partner.role,
                    "profile_picture": _get_profile_pic(partner),
                    "last_message": last_msg.content if last_msg else "",
                    "last_message_time": last_msg.created_at.strftime("%Y-%m-%d %H:%M") if last_msg else "",
                    "unread_count": unread,
                })
            except User.DoesNotExist:
                pass

        conversations.sort(key=lambda x: x['last_message_time'], reverse=True)
        return Response({"conversations": conversations})


class DirectMessageAPIView(APIView):
    """Get or send messages in a conversation with a specific user."""
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        from users.models import User
        try:
            partner = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "المستخدم غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        me = request.user
        messages = DirectMessage.objects.filter(
            Q(sender=me, receiver=partner) | Q(sender=partner, receiver=me)
        ).order_by('created_at')

        # Mark unread as read
        DirectMessage.objects.filter(sender=partner, receiver=me, is_read=False).update(is_read=True)

        return Response({
            "partner": {
                "id": partner.id,
                "username": partner.username,
                "role": partner.role,
                "profile_picture": _get_profile_pic(partner),
            },
            "messages": [_serialize_dm(m, me.id) for m in messages]
        })

    def post(self, request, user_id):
        from users.models import User
        try:
            partner = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "المستخدم غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        content = request.data.get('content', '').strip()
        if not content:
            return Response({"error": "الرسالة لا يمكن أن تكون فارغة."}, status=status.HTTP_400_BAD_REQUEST)

        msg = DirectMessage.objects.create(sender=request.user, receiver=partner, content=content)
        return Response({"message": _serialize_dm(msg, request.user.id)}, status=status.HTTP_201_CREATED)


# ─── Doctor Review (kept for compatibility) ────────────────────────────────────

class AddDoctorReviewAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        from .services.review_service import DoctorReviewService
        user = request.user
        if user.role != 'PATIENT':
            return Response({"error": "فقط المرضى يمكنهم إضافة تقييمات."}, status=status.HTTP_403_FORBIDDEN)

        doctor_id = request.data.get('doctor_id')
        rating = request.data.get('rating')
        comment = request.data.get('comment', "")

        if not doctor_id or not rating:
            return Response({"error": "يرجى تحديد رقم الطبيب والتقييم."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            review = DoctorReviewService.add_review(patient=user, doctor_id=doctor_id, rating=rating, comment=comment)
            return Response({"message": "تم إضافة تقييمك بنجاح!", "review_id": review.id}, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)