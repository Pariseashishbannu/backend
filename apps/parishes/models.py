from django.db import models

class Diocese(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=32, unique=True)
    
    def __str__(self):
        return self.name

class Deanery(models.Model):
    diocese = models.ForeignKey(Diocese, on_delete=models.CASCADE, related_name='deaneries')
    name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name

class Parish(models.Model):
    deanery = models.ForeignKey(Deanery, on_delete=models.SET_NULL, null=True, related_name='parishes')
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)
    contact_email = models.EmailField(blank=True)
    phone = models.CharField(max_length=32, blank=True)
    
    def __str__(self):
        return self.name
