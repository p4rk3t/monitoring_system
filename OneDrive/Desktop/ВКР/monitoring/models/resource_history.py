from django.db import models
from django.utils import timezone

class ResourceHistory(models.Model):
    computer = models.ForeignKey(
        'Computer', 
        on_delete=models.CASCADE, 
        related_name='resource_history'
    )
    timestamp = models.DateTimeField(default=timezone.now, db_index=True)
    
    # RAM метрики
    ram_free_mb = models.IntegerField()
    ram_total_mb = models.IntegerField()
    
    # Root (диск) метрики
    root_free_gb = models.IntegerField(null=True, blank=True)
    root_total_gb = models.IntegerField(null=True, blank=True)
    
    # Swap метрики
    swap_free_gb = models.IntegerField(null=True, blank=True)
    swap_total_gb = models.IntegerField(null=True, blank=True)
    
    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['computer', 'timestamp']),
        ]
    
    def __str__(self):
        return f"{self.computer.computername} - {self.timestamp.strftime('%Y-%m-%d %H:%M')}"