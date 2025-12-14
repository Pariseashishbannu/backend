from django.db import models
from apps.parishes.models import Parish

class Family(models.Model):
    parish = models.ForeignKey(Parish, on_delete=models.CASCADE, related_name='families')
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} ({self.parish.name})"

class Parishioner(models.Model):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('migrated', 'Migrated'),
        ('deceased', 'Deceased'),
        ('inactive', 'Inactive'),
    )

    family = models.ForeignKey(Family, on_delete=models.SET_NULL, null=True, blank=True, related_name='members')
    parish = models.ForeignKey(Parish, on_delete=models.CASCADE, related_name='parishioners')
    first_name = models.CharField(max_length=128)
    last_name = models.CharField(max_length=128)
    dob = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=32, blank=True)
    email = models.EmailField(blank=True)
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
