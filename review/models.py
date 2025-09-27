from django.db import models

from cars.models import Cars
from account.models import CustomUser

class Comment(models.Model):
    car = models.ForeignKey(Cars, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='comments')
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
