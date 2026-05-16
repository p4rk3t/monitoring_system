from django.shortcuts import render
from django.db.models import Q
from ..models import Computer, Package

def search(request):
    """Глобальный поиск"""
    query = request.GET.get('q', '')
    
    computers = []
    packages = []
    
    if query:
        computers = Computer.objects.filter(
            Q(computername__icontains=query) |
            Q(ip__icontains=query) |
            Q(kernel__icontains=query)
        )
        
        packages = Package.objects.filter(
            name__icontains=query
        )
    
    context = {
        'query': query,
        'computers': computers,
        'packages': packages,
    }
    
    return render(request, 'monitoring/search.html', context)