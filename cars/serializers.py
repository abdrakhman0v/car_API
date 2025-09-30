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
        extra_kwargs = {
                'category':{'required':True}
                        }
        
    def validate_year(self, value):
        if len(str(value)) != 4:
            raise serializers.ValidationError('Enter the year correctly')
        if value < 0:
            raise serializers.ValidationError('Year can not be negative')
        return value

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError('Price can not be negative')
        return value

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['user'] = instance.user.username if instance else None
        repr['category'] = CategorySerializer(instance=instance.category).data if instance else None
        return repr
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user 
        return super().create(validated_data)