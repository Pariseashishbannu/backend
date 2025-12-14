from django.db import models
from django.conf import settings
from apps.parishes.models import Parish

class PastoralReport(models.Model):
    parish = models.ForeignKey(Parish, on_delete=models.CASCADE, related_name='pastoral_reports')
    month = models.DateField()  # Use first day of month
    masses_count = models.PositiveIntegerField(default=0)
    confessions_count = models.PositiveIntegerField(default=0)
    sick_calls = models.PositiveIntegerField(default=0)
    baptisms_count = models.PositiveIntegerField(default=0)
    marriages_count = models.PositiveIntegerField(default=0)
    deaths_count = models.PositiveIntegerField(default=0)
    
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    review_status = models.CharField(max_length=32, default='pending') # pending, approved, rejected
    comments = models.TextField(blank=True)

    def __str__(self):
        return f"Report {self.month} - {self.parish.name}"
