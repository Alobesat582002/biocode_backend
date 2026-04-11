from django.urls import path
from .views import AddDoctorReviewAPIView, CommunityPostAPIView

urlpatterns = [
    path('add-review/', AddDoctorReviewAPIView.as_view(), name='add_review'),
    path('posts/', CommunityPostAPIView.as_view(), name='community_posts'),
]