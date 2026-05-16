from django.db import models


class Computer(models.Model):
    computername = models.CharField(max_length=255, unique=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    lastentry = models.DateTimeField(auto_now=True)
    kernel = models.CharField(max_length=255, blank=True, null=True)
    last_reboot = models.DateTimeField(null=True, blank=True)
    swap_total_gb = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    swap_free_gb = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    root_total_gb = models.IntegerField(null=True, blank=True)
    root_free_gb = models.IntegerField(null=True, blank=True)
    disks_total_gb = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    cpu_cores = models.IntegerField(null=True, blank=True)
    ram_total_mb=models.IntegerField(null=True, blank=True)
    ram_free_mb=models.IntegerField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-lastentry']
    
    def __str__(self):
        return self.computername
    
    @property
    def ram_free_percent(self):
        return round((self.ram_free_mb/self.ram_total_mb)*100)
    
    @property
    def root_free_percent(self):
        return round((self. root_free_gb/self.root_total_gb)*100)
    
    @property
    def swap_free_percent(self):
        return round((self.swap_free_gb/self.swap_total_gb)*100)

   
    

    @staticmethod
    def get_progress_color(percent):
        """Универсальная функция для получения цвета прогресс-бара"""
        if percent is None:
            return 'secondary'
        if percent <= 20:
            return 'danger'
        elif percent < 35:
            return 'warning'
        else:
            return 'success'
    
    @property
    def ram_color(self):
        return self.get_progress_color(self.ram_free_percent)
    
    @property
    def root_color(self):
        return self.get_progress_color(self.root_free_percent)
    
    @property
    def swap_color(self):
        return self.get_progress_color(self.swap_free_percent)