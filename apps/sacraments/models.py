from django.db import models
from django.conf import settings
from apps.parishes.models import Parish
from apps.parishioners.models import Parishioner

class Sacrament(models.Model):
    SACRAMENT_TYPES = (
        ('baptism', 'Baptism'),
        ('communion', 'First Holy Communion'),
        ('confirmation', 'Confirmation'),
        ('marriage', 'Marriage'),
        ('death', 'Death'),
    )

    parishioner = models.ForeignKey(Parishioner, on_delete=models.CASCADE, null=True, blank=True, related_name='sacraments')
    parish = models.ForeignKey(Parish, on_delete=models.CASCADE, related_name='sacraments')
    type = models.CharField(max_length=32, choices=SACRAMENT_TYPES)
    date = models.DateField()
    officiant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='officiated_sacraments')
    record = models.JSONField(default=dict, blank=True)  # store extra fields: godparents, witnesses
    certificate_file = models.CharField(max_length=512, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_type_display()} - {self.parishioner}"
