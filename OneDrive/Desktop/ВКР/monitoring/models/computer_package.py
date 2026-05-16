from django.db import models

class ComputerPackage(models.Model):
    computer = models.ForeignKey(
        'Computer',  # ← строка, не имя класса
        on_delete=models.CASCADE,
        related_name='computer_package'
    )
    package = models.ForeignKey(
        'Package',
        on_delete=models.CASCADE,
        related_name='computer_package'
    )
    install_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='installed')
    
    class Meta:
        unique_together = ['computer', 'package']
    
    def __str__(self):
        # Здесь computer будет доступен, так как это свойство объекта
        return f"{self.computer.computername} - {self.package.name}"