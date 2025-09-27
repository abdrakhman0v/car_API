from rest_framework import serializers

from .models import Comment
from cars.serializers import CarSerializer

class CommentDetailSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)
    created_at=serializers.DateTimeField(format="%d-%m-%Y %H:%M", read_only=True)
    updated_at=serializers.DateField(format="%d-%m-%Y", read_only=True)

    class Meta:
        model = Comment
        fields = ['body', 'user', 'created_at', 'updated_at']
                        
class CommentSerializer(serializers.ModelSerializer):
    comment = CommentDetailSerializer(source='*', read_only=True)
    car = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = ['comment','id', 'car']

    def validate(self, attrs):
        attrs['user'] = self.context['request'].user 
        return attrs
    
    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['car'] = CarSerializer(instance=instance.car).data
        return repr
    