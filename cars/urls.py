from django.urls import path, include
from .views import CarListCreateAPIView, CarRetrieveUpdateDestroyAPIView, CategoryListCreateAPIView, CategoryRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('cars/', CarListCreateAPIView.as_view()),
    path('cars/<int:pk>/',CarRetrieveUpdateDestroyAPIView.as_view()),
    path('category/', CategoryListCreateAPIView.as_view()),
    path('category/<int:pk>/', CategoryRetrieveUpdateDestroyAPIView.as_view())
]