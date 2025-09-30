from django.shortcuts import render, get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter

from .serializers import CarSerializer, CategorySerializer
from .models import Cars, Category
from .filters import CarsFilter, CategoryFilter
from .pagination import CarsPagination
from .permissions import IsAuthorOrAdmin

class CarListCreateAPIView(generics.ListCreateAPIView):
    queryset = Cars.objects.all()
    serializer_class = CarSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['brand','model','year','category']
    filterset_class = CarsFilter
    ordering_fields = ['brand', 'model', 'price', 'year']
    pagination_class = CarsPagination


class CarRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cars.objects.all()
    serializer_class = CarSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['brand','model','year']
    filterset_class = CarsFilter
    ordering_fields = ['brand', 'model', 'price', 'year']
    pagination_class = CarsPagination

    def get_permissions(self):
        if self.request.method in ['PUT','PATCH','DELETE']:
            permission_classes = [IsAuthorOrAdmin]
        else:
            permission_classes = [IsAuthenticatedOrReadOnly]
        return [permission() for permission in permission_classes]


class CategoryListCreateAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filterset_class = CategoryFilter
    pagination_class = CarsPagination

    def get_permissions(self):
        if self.request.method in ['POST', 'PUT', 'PATCH', 'DELETE']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [IsAuthenticatedOrReadOnly]
        return [permission() for permission in permission_classes]
        

class CategoryRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filterset_class = CategoryFilter
    pagination_class = CarsPagination

    def get_permissions(self):
        if self.request.method in ['PUT','PATCH','DELETE']:
            permission_classes = [IsAuthorOrAdmin]
        else:
            permission_classes = [IsAuthenticatedOrReadOnly]
        return [permission() for permission in permission_classes] 











