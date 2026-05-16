from django.urls import path
from . import views

urlpatterns = [
    # Главная
    path('', views.dashboard, name='dashboard'),
    
    # Компьютеры
    path('computers/', views.computers_list, name='computers_list'),
    path('computer/<int:computer_id>/', views.computer_detail, name='computer_detail'),
    path('computers/low-disk/', views.low_root_list, name='low_root_list'),
    path('computers/low-ram/', views.low_ram_list, name='low_ram_list'),

    
    # Пакеты
    path('packages/', views.packages_list, name='packages_list'),
    path('packages/<str:package_name>/', views.package_versions, name='package_versions'),
    path('packages/<str:package_name>/<str:package_version>/', views.package_detail, name='package_detail'),
    
    # API
    path('api/computer/<int:computer_id>/search-packages/', views.search_packages_api, name='search_packages_api'),
    
    # Поиск
    path('search/', views.search, name='search'),
]