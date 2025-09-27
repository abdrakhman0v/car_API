from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.crypto import get_random_string

from .manager import UserManager

class CustomUser(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=False)
    activation_code = models.CharField(max_length=100, blank=True)

    objects = UserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def create_activation_code(self):
        code = get_random_string(100)
        self.activation_code = code