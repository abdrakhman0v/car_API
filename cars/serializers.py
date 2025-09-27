from rest_framework import serializers

from .models import Cars, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cars
        fields = '__all__'

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['user'] = instance.user.username if instance else None
        repr['category'] = CategorySerializer(instance=instance.category).data if instance else None
        return repr
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user 
        return super().create(validated_data)