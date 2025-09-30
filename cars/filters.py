import django_filters

from .models import Cars, Category

class CarsFilter(django_filters.FilterSet):
    brand = django_filters.CharFilter(lookup_expr='icontains')
    # category = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Cars
        fields = ['brand', 'model', 'year', 'user']

class CategoryFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    
    class Meta:
        model = Category
        fields = '__all__'