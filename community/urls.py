from django.urls import path
from .views import (
    AddDoctorReviewAPIView,
    CommunityPostAPIView,
    PostDetailAPIView,
    PostLikeAPIView,
    PostCommentsAPIView,
    PublicUserProfileAPIView,
    ConversationsAPIView,
    DirectMessageAPIView,
)

urlpatterns = [
    path('add-review/',                     AddDoctorReviewAPIView.as_view(),  name='add_review'),
    path('posts/',                          CommunityPostAPIView.as_view(),    name='community_posts'),
    path('posts/<int:post_id>/',            PostDetailAPIView.as_view(),       name='post_detail'),
    path('posts/<int:post_id>/like/',       PostLikeAPIView.as_view(),         name='post_like'),
    path('posts/<int:post_id>/comments/',   PostCommentsAPIView.as_view(),     name='post_comments'),
    path('users/<int:user_id>/profile/',    PublicUserProfileAPIView.as_view(),name='public_profile'),
    path('messages/',                       ConversationsAPIView.as_view(),    name='conversations'),
    path('messages/<int:user_id>/',         DirectMessageAPIView.as_view(),    name='direct_messages'),
]