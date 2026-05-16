from django.db import models

class Package(models.Model):
    name = models.CharField(max_length=255)
    version = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    vendor = models.CharField(max_length=100, blank=True, null=True)
    
    class Meta:
        unique_together = ['name', 'version']
        ordering = ['name', '-version']
    
    def __str__(self):
        return f"{self.name} ({self.version})"


