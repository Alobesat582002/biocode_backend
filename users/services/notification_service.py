from users.models import Notification

class NotificationService:
    @staticmethod
    def send_notification(user, title, message, notification_type='SYSTEM'):
        """
        تقوم بإنشاء إشعار داخلي يظهر للمستخدم في المنصة.
        """
        return Notification.objects.create(
            user=user,
            title=title,
            message=message,
            notification_type=notification_type
        )
