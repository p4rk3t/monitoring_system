from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.core.paginator import Paginator
from django.db.models import Q
from ..models import Computer, ComputerPackage

def search_packages_api(request, computer_id):
    """API для поиска и пагинации пакетов"""
    computer = get_object_or_404(Computer, id=computer_id)
    search_query = request.GET.get('q', '')
    page = request.GET.get('page', 1)
    
    # Базовый запрос
    computer_packages = ComputerPackage.objects.filter(
        computer=computer
    ).select_related('package')
    
    # Фильтрация по поисковому запросу
    if search_query:
        computer_packages = computer_packages.filter(
            Q(package__name__icontains=search_query) |
            Q(package__description__icontains=search_query)
        )
    
    # Сортировка
    computer_packages = computer_packages.order_by('package__name')
    
    # Пагинация (по 50 пакетов на страницу)
    paginator = Paginator(computer_packages, 50)
    page_obj = paginator.get_page(page)
    
    total_count = ComputerPackage.objects.filter(computer=computer).count()
    filtered_count = computer_packages.count()
    
    # Рендерим таблицу
    html = render_to_string('monitoring/_packages_table.html', {
        'packages': page_obj,
        'search_query': search_query,
        'page': page_obj,
        'total_packages_count': total_count,
        'filtered_count': filtered_count,
    })
    
    return JsonResponse({
        'html': html,
        'total_count': total_count,
        'filtered_count': filtered_count,
        'has_next': page_obj.has_next(),
        'has_previous': page_obj.has_previous(),
        'current_page': page_obj.number,
        'total_pages': paginator.num_pages,
    })