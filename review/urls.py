from django.urls import path

from .views import CommentListCreateAPIView, CommentRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('comment/',CommentListCreateAPIView.as_view()),
    path('comment/<int:pk>/', CommentRetrieveUpdateDestroyAPIView.as_view())
]