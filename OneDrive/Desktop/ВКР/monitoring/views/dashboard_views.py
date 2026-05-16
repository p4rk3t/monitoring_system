from django.shortcuts import render
from django.db.models import F
from ..models import Computer, Package

def dashboard(request):
    """Главная панель мониторинга"""
    # Статистика
    total_computers = Computer.objects.count()
    total_packages = Package.objects.count()

    low_disk_computers = Computer.objects.filter(
        root_free_gb__lt=F('root_total_gb') * 0.201,  # 20% от общей памяти
        root_free_gb__isnull=False,
        root_total_gb__isnull=False
    )[:5]

    low_ram_computers = Computer.objects.filter(
        ram_free_mb__lt=F('ram_total_mb') * 0.201,  # 20% от общей памяти
        ram_free_mb__isnull=False,
        ram_total_mb__isnull=False
    )[:5]
    
    # Недавно обновленные компьютеры
    recent_computers = Computer.objects.all().order_by('-updated_at')[:10]
    
    # Статистика по использованию swap
    high_swap_computers = Computer.objects.exclude(
        swap_total_gb=0
    ).filter(
        swap_total_gb__isnull=False
    )[:5]
    
    context = {
        'total_computers': total_computers,
        'total_packages': total_packages,
        'low_disk_computers': low_disk_computers,
        'recent_computers': recent_computers,
        'high_swap_computers': high_swap_computers,
        'low_ram_computers': low_ram_computers,
    }
    
    return render(request, 'monitoring/dashboard.html', context)
