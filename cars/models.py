from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Category(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Cars(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=50)
    year = models.IntegerField(null=True)
    price = models.IntegerField(null=True)
    description = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cars', blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category', null=True)

    def __str__(self):
        return f'{self.brand} {self.model}'
    

