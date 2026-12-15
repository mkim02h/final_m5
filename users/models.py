from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    # AbstractUser уже содержит: username, password, email,
    # first_name, last_name, is_staff, is_active, date_joined и т.д.
    # Свои поля добавляйте при необходимости:
    # bio = models.TextField(blank=True)
    # avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    pass
    
    def __str__(self):
        return self.username