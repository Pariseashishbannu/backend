from django.contrib.auth.models import AbstractUser
from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=64, unique=True)
    permissions = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    # username/email, first_name, last_name are inherited
    is_clergy = models.BooleanField(default=False)
    roles = models.ManyToManyField(Role, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    parish = models.ForeignKey('parishes.Parish', on_delete=models.SET_NULL, null=True, blank=True, related_name='users')

    def __str__(self):
        return self.username
