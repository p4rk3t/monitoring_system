from .dashboard_views import dashboard
from .computer_views import computers_list, computer_detail, low_root_list, low_ram_list
from .package_views import packages_list, package_versions, package_detail
from .api_views import search_packages_api
from .search_views import search

__all__ = [
    'dashboard',
    'computers_list',
    'computer_detail',
    'low_root_list',
    'low_ram_list',
    'packages_list',
    'package_versions',
    'package_detail',
    'search_packages_api',
    'search',
]