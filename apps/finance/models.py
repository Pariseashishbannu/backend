from django.db import models
from apps.parishes.models import Parish
from apps.parishioners.models import Parishioner

class Donation(models.Model):
    parish = models.ForeignKey(Parish, on_delete=models.CASCADE, related_name='donations')
    donor = models.ForeignKey(Parishioner, on_delete=models.SET_NULL, null=True, blank=True, related_name='donations')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    method = models.CharField(max_length=32, default='cash') # cash, online, check
    received_at = models.DateTimeField(auto_now_add=True)
    transaction_id = models.CharField(max_length=128, blank=True)
    purpose = models.CharField(max_length=255, blank=True) # Tithe, Project, etc.

    def __str__(self):
        return f"{self.amount} - {self.parish.name}"
