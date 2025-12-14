from django.db import models
from django.conf import settings
from apps.parishes.models import Parish

class Announcement(models.Model):
    parish = models.ForeignKey(Parish, on_delete=models.CASCADE, related_name='announcements', null=True, blank=True) # Null for diocese-wide
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title
