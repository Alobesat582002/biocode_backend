from ..models import Post

class PostService:
    @staticmethod
    def create_post(user, content):
        """إنشاء منشور جديد بعد التحقق من المحتوى."""
        if not content or len(content.strip()) == 0:
            raise ValueError("محتوى المنشور لا يمكن أن يكون فارغاً.")
        
        return Post.objects.create(author=user, content=content)

    @staticmethod
    def get_all_posts():
        """جلب جميع المنشورات مرتبة من الأحدث إلى الأقدم."""
        return Post.objects.all().order_by('-created_at')