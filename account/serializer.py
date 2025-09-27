from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
          model = User
          fields = 'username', 'email', 'password', 'p2'
    p2 = serializers.CharField(min_length=8, max_length=25, required=True, write_only=True)

    def validate(self, attrs):
        p1 = attrs.get('password')
        p2 = attrs.pop('p2')

        if p1 != p2:
             raise serializers.ValidationError("Passwords didn't match.")
        return attrs
    
    def create(self, validated_data):
         user = User.objects.create_user(**validated_data)
         return user
    