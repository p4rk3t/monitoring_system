from django.shortcuts import render, get_object_or_404
from django.db.models import Count, Q, F, Max
from ..models import Computer, Package, ComputerPackage

def packages_list(request):
    """Список уникальных пакетов (группировка по имени)"""
    # Группируем пакеты по имени, считаем количество установок и версий
    packages = Package.objects.values('name').annotate(
        total_installs=Count('computer_package', distinct=True),  # Общее количество установок
        versions_count=Count('id', distinct=True),  # Количество разных версий
        latest_version=Max('version')  # Последняя версия
    ).order_by('name')
    
    # Добавляем описание (берем из любого пакета с таким именем)
    for package in packages:
        first_package = Package.objects.filter(name=package['name']).first()
        package['description'] = first_package.description if first_package else ''
        package['vendor'] = first_package.vendor if first_package else ''
    
    search_query = request.GET.get('search')
    if search_query:
        packages = packages.filter(name__icontains=search_query)
    
    context = {
        'packages': packages,
        'search_query': search_query,
    }
    
    return render(request, 'monitoring/packages_list.html', context)


def package_versions(request, package_name):
    """Список всех версий конкретного пакета"""
    # Получаем все версии пакета
    versions = Package.objects.filter(name=package_name).annotate(
        install_count=Count('computer_package')
    ).order_by('-version')  # Сначала новые версии
    
    # Информация о пакете (общая)
    package_info = {
        'name': package_name,
        'description': versions[0].description if versions else '',
        'vendor': versions[0].vendor if versions else '',
        'total_installs': sum(v.install_count for v in versions),
        'versions_count': versions.count()
    }
    
    context = {
        'package_name': package_name,
        'package_info': package_info,
        'versions': versions,
    }
    
    return render(request, 'monitoring/package_versions.html', context)


def package_detail(request, package_name, package_version):
    """Детальная информация о конкретной версии пакета"""
    # Получаем конкретную версию пакета
    package = get_object_or_404(Package, name=package_name, version=package_version)
    
    # Получаем компьютеры с этой версией
    computers = Computer.objects.filter(
        computer_package__package=package
    ).annotate(
        install_date=F('computer_package__install_date')
    )
    
    # Статистика по версии
    total_installs = computers.count()
    
    # Другие версии этого пакета
    other_versions = Package.objects.filter(name=package_name).exclude(
        version=package_version
    ).annotate(
        install_count=Count('computer_package')
    ).order_by('-version')
    
    context = {
        'package': package,
        'computers': computers,
        'total_installs': total_installs,
        'other_versions': other_versions,
    }
    
    return render(request, 'monitoring/package_detail.html', context)