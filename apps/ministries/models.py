from django.db import models
from apps.parishes.models import Parish
from apps.parishioners.models import Parishioner

class Ministry(models.Model):
    parish = models.ForeignKey(Parish, on_delete=models.CASCADE, related_name='ministries')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    leader_name = models.CharField(max_length=100, blank=True)
    members = models.ManyToManyField(Parishioner, related_name='ministries', blank=True)
    
    def __str__(self):
        return f"{self.name} ({self.parish.name})"
