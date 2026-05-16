from django.shortcuts import render, get_object_or_404
from django.db.models import Q, F
from ..models import Computer, ResourceHistory, ComputerPackage

def computers_list(request):
    """Список всех компьютеров"""
    computers = Computer.objects.all().order_by('-updated_at')
    
    # Поиск
    search_query = request.GET.get('search')
    if search_query:
        computers = computers.filter(
            Q(computername__icontains=search_query) |
            Q(ip__icontains=search_query)
        )
    
    context = {
        'computers': computers,
        'search_query': search_query,
    }
    
    return render(request, 'monitoring/computers.html', context)


def computer_detail(request, computer_id):
    """Детальная страница компьютера с графиками RAM, Swap и Root"""
    
    # Получаем информацию о компьютере
    computer = get_object_or_404(Computer, id=computer_id)
    
    # Получаем историю ресурсов для графика (последние 7 записей)
    history = ResourceHistory.objects.filter(
        computer_id=computer_id
    ).order_by('-timestamp')[:7]
    
    # Переворачиваем для хронологического порядка
    history = list(reversed(history))
    
    # Подготавливаем данные для графиков
    chart_labels = []
    ram_data = []
    swap_data = []
    root_data = []
    
    for record in history:
        chart_labels.append(record.timestamp.strftime('%d.%m %H:%M'))
        
        # Вычисляем процент использованной RAM
        if record.ram_total_mb and record.ram_total_mb > 0:
            ram_used_percent = round(
                ((record.ram_total_mb - record.ram_free_mb) / record.ram_total_mb) * 100, 
                1
            )
        else:
            ram_used_percent = 0
        ram_data.append(ram_used_percent)
        
        # Вычисляем процент использованного Swap
        if record.swap_total_gb and record.swap_total_gb > 0:
            swap_used_percent = round(
                ((record.swap_total_gb - record.swap_free_gb) / record.swap_total_gb) * 100, 
                1
            )
        else:
            swap_used_percent = 0
        swap_data.append(swap_used_percent)
        
        # Вычисляем процент использованного Root
        if record.root_total_gb and record.root_total_gb > 0:
            root_used_percent = round(
                ((record.root_total_gb - record.root_free_gb) / record.root_total_gb) * 100, 
                1
            )
        else:
            root_used_percent = 0
        root_data.append(root_used_percent)
    
    # Получаем первые 20 пакетов для начальной загрузки
    first_packages = ComputerPackage.objects.filter(
        computer=computer
    ).select_related('package').order_by('package__name')[:20]
    
    total_packages_count = ComputerPackage.objects.filter(computer=computer).count()
    
    context = {
        'computer': computer,
        'packages': first_packages,
        'total_packages_count': total_packages_count,
        'chart_labels': chart_labels,
        'ram_data': ram_data,
        'swap_data': swap_data,
        'root_data': root_data,
    }
    
    return render(request, 'monitoring/computer_detail.html', context)


def low_root_list(request):
    """Страница с компьютерами, у которых мало свободного места на диске"""
    # Получаем все компьютеры
    computers = Computer.objects.filter(
        root_total_gb__isnull=False,
        root_free_gb__isnull=False
    )
    
    # Вычисляем процент и фильтруем
    low_disk_computers = []
    for computer in computers:
        if computer.root_total_gb and computer.root_free_gb:
            free_percent = (computer.root_free_gb / computer.root_total_gb) * 100
            if free_percent < 35:
                # Добавляем вычисленный процент к объекту
                computer.free_percent = round(free_percent, 1)
                low_disk_computers.append(computer)
    
    # Сортируем по проценту (сначала самые критичные)
    low_disk_computers.sort(key=lambda x: x.free_percent)
    
    context = {
        'low_disk_computers': low_disk_computers,
        'title': 'Компьютеры с низким свободным местом',
        'icon': 'fas fa-exclamation-triangle',
        'bg_color': 'bg-danger',
    }
    
    return render(request, 'monitoring/low_root_list.html', context)


def low_ram_list(request):
    """Страница с компьютерами, у которых мало свободной оперативной памяти"""
    # Получаем все компьютеры
    computers = Computer.objects.filter(
        ram_total_mb__isnull=False,
        ram_free_mb__isnull=False
    )
    
    # Вычисляем процент и фильтруем
    low_ram_computers = []
    for computer in computers:
        if computer.ram_total_mb and computer.ram_free_mb:
            free_percent = (computer.ram_free_mb / computer.ram_total_mb) * 100
            if free_percent < 35:
                # Добавляем вычисленный процент к объекту
                computer.free_percent = round(free_percent, 1)
                low_ram_computers.append(computer)
    
    # Сортируем по проценту (сначала самые критичные)
    low_ram_computers.sort(key=lambda x: x.free_percent)
    
    context = {
        'low_ram_computers': low_ram_computers,
        'title': 'Компьютеры с малой свободной оперативной памятью',
        'icon': 'fas fa-exclamation-triangle',
        'bg_color': 'bg-danger',
    }
    
    return render(request, 'monitoring/low_ram_list.html', context)