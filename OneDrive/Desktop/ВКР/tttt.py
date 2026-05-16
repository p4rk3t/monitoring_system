# add_test_data.py
import os
import django
from datetime import datetime, timedelta
import random

# Настройка Django окружения
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory.settings')
django.setup()

from monitoring.models import Computer, Package, ComputerPackage

def create_computers():
    """Создание тестовых компьютеров"""
    computers_data = [
        {
            'computername': 'server-01',
            'ip': '192.168.1.10',
            'kernel': '5.15.0-91-generic',
            'last_reboot': datetime.now() - timedelta(days=2),
            'swap_total_gb': 4.00,
            'swap_free_gb': 3.20,
            'root_total_gb': 100,
            'root_free_gb': 15,
            'disks_total_gb': 500.00,
            'cpu_cores': 8,
            'ram_total_mb': 16384,
            'ram_free_mb': 2048
        },
        {
            'computername': 'server-02',
            'ip': '192.168.1.11',
            'kernel': '5.15.0-91-generic',
            'last_reboot': datetime.now() - timedelta(days=5),
            'swap_total_gb': 8.00,
            'swap_free_gb': 7.50,
            'root_total_gb': 200,
            'root_free_gb': 180,
            'disks_total_gb': 1000.00,
            'cpu_cores': 16,
            'ram_total_mb': 32768,
            'ram_free_mb': 8192
        },
        {
            'computername': 'workstation-01',
            'ip': '192.168.1.20',
            'kernel': '6.2.0-35-generic',
            'last_reboot': datetime.now() - timedelta(days=1),
            'swap_total_gb': 2.00,
            'swap_free_gb': 0.50,
            'root_total_gb': 50,
            'root_free_gb': 5,
            'disks_total_gb': 250.00,
            'cpu_cores': 4,
            'ram_total_mb': 8192,
            'ram_free_mb': 1024
        },
        {
            'computername': 'workstation-02',
            'ip': '192.168.1.21',
            'kernel': '6.2.0-35-generic',
            'last_reboot': datetime.now() - timedelta(days=3),
            'swap_total_gb': 2.00,
            'swap_free_gb': 1.80,
            'root_total_gb': 50,
            'root_free_gb': 25,
            'disks_total_gb': 250.00,
            'cpu_cores': 4,
            'ram_total_mb': 8192,
            'ram_free_mb': 4096
        },
        {
            'computername': 'dev-pc-01',
            'ip': '192.168.1.30',
            'kernel': '5.19.0-45-generic',
            'last_reboot': datetime.now() - timedelta(days=7),
            'swap_total_gb': 4.00,
            'swap_free_gb': 3.90,
            'root_total_gb': 120,
            'root_free_gb': 80,
            'disks_total_gb': 512.00,
            'cpu_cores': 6,
            'ram_total_mb': 16384,
            'ram_free_mb': 4096
        },
        {
            'computername': 'dev-pc-02',
            'ip': '192.168.1.31',
            'kernel': '5.19.0-45-generic',
            'last_reboot': datetime.now() - timedelta(days=4),
            'swap_total_gb': 4.00,
            'swap_free_gb': 2.50,
            'root_total_gb': 120,
            'root_free_gb': 30,
            'disks_total_gb': 512.00,
            'cpu_cores': 6,
            'ram_total_mb': 16384,
            'ram_free_mb': 2048
        },
        {
            'computername': 'db-server-01',
            'ip': '192.168.1.40',
            'kernel': '5.15.0-91-generic',
            'last_reboot': datetime.now() - timedelta(days=10),
            'swap_total_gb': 16.00,
            'swap_free_gb': 14.00,
            'root_total_gb': 500,
            'root_free_gb': 100,
            'disks_total_gb': 2000.00,
            'cpu_cores': 32,
            'ram_total_mb': 65536,
            'ram_free_mb': 16384
        },
        {
            'computername': 'web-server-01',
            'ip': '192.168.1.50',
            'kernel': '5.15.0-91-generic',
            'last_reboot': datetime.now() - timedelta(days=3),
            'swap_total_gb': 8.00,
            'swap_free_gb': 6.00,
            'root_total_gb': 100,
            'root_free_gb': 20,
            'disks_total_gb': 500.00,
            'cpu_cores': 8,
            'ram_total_mb': 16384,
            'ram_free_mb': 4096
        },
        {
            'computername': 'backup-server',
            'ip': '192.168.1.60',
            'kernel': '5.15.0-91-generic',
            'last_reboot': datetime.now() - timedelta(days=15),
            'swap_total_gb': 4.00,
            'swap_free_gb': 3.50,
            'root_total_gb': 200,
            'root_free_gb': 150,
            'disks_total_gb': 4000.00,
            'cpu_cores': 4,
            'ram_total_mb': 8192,
            'ram_free_mb': 2048
        },
        {
            'computername': 'test-pc-03',
            'ip': '192.168.1.70',
            'kernel': '6.5.0-28-generic',
            'last_reboot': datetime.now() - timedelta(days=1),
            'swap_total_gb': 2.00,
            'swap_free_gb': 1.20,
            'root_total_gb': 60,
            'root_free_gb': 8,
            'disks_total_gb': 240.00,
            'cpu_cores': 2,
            'ram_total_mb': 4096,
            'ram_free_mb': 512
        }
    ]
    
    computers = []
    for data in computers_data:
        # Обновляем lastentry (случайное время в последние 30 минут)
        data['lastentry'] = datetime.now() - timedelta(minutes=random.randint(0, 30))
        
        computer, created = Computer.objects.update_or_create(
            computername=data['computername'],
            defaults=data
        )
        computers.append(computer)
        if created:
            print(f"✓ Создан компьютер: {computer.computername}")
        else:
            print(f"✓ Обновлен компьютер: {computer.computername}")
    
    return computers

def create_packages():
    """Создание тестовых пакетов"""
    packages_data = [
        {'name': 'nginx', 'version': '1.24.0', 'description': 'High-performance HTTP server', 'vendor': 'NGINX Inc.'},
        {'name': 'nginx', 'version': '1.26.0', 'description': 'High-performance HTTP server', 'vendor': 'NGINX Inc.'},
        {'name': 'docker', 'version': '24.0.5', 'description': 'Container management platform', 'vendor': 'Docker Inc.'},
        {'name': 'docker', 'version': '25.0.0', 'description': 'Container management platform', 'vendor': 'Docker Inc.'},
        {'name': 'postgresql', 'version': '15.3', 'description': 'PostgreSQL database', 'vendor': 'PostgreSQL Global Development Group'},
        {'name': 'postgresql', 'version': '16.0', 'description': 'PostgreSQL database', 'vendor': 'PostgreSQL Global Development Group'},
        {'name': 'python3', 'version': '3.11.4', 'description': 'Python programming language', 'vendor': 'Python Software Foundation'},
        {'name': 'python3', 'version': '3.12.0', 'description': 'Python programming language', 'vendor': 'Python Software Foundation'},
        {'name': 'redis', 'version': '7.2.0', 'description': 'In-memory data structure store', 'vendor': 'Redis Ltd.'},
        {'name': 'mysql', 'version': '8.0.33', 'description': 'MySQL database server', 'vendor': 'Oracle Corporation'},
        {'name': 'git', 'version': '2.40.0', 'description': 'Distributed version control system', 'vendor': 'Git Developers'},
        {'name': 'vim', 'version': '9.0', 'description': 'Vi IMproved text editor', 'vendor': 'Vim Developers'},
        {'name': 'curl', 'version': '8.0.0', 'description': 'Command line tool for transferring data', 'vendor': 'curl Contributors'},
        {'name': 'openssl', 'version': '3.1.0', 'description': 'SSL/TLS cryptography library', 'vendor': 'OpenSSL Project'},
    ]
    
    packages = []
    for data in packages_data:
        package, created = Package.objects.update_or_create(
            name=data['name'],
            version=data['version'],
            defaults={'description': data['description'], 'vendor': data['vendor']}
        )
        packages.append(package)
        if created:
            print(f"✓ Создан пакет: {package.name} {package.version}")
        else:
            print(f"✓ Обновлен пакет: {package.name} {package.version}")
    
    return packages

def create_installations(computers, packages):
    """Создание связей (установка пакетов на компьютеры)"""
    # Определяем, какие пакеты на каких компьютерах должны быть
    installations = [
        # server-01 (веб-сервер)
        (0, 0), (0, 1),  # nginx 1.24 и 1.26
        (0, 2),  # docker 24.0.5
        (0, 4),  # postgresql 15.3
        (0, 6),  # python3 3.11.4
        (0, 8),  # redis
        (0, 10), # git
        (0, 12), # curl
        
        # server-02 (базовый сервер)
        (1, 0),  # nginx 1.24
        (1, 2),  # docker 24.0.5
        (1, 5),  # postgresql 16.0
        (1, 7),  # python3 3.12.0
        (1, 9),  # mysql
        
        # workstation-01 (рабочая станция)
        (2, 0),  # nginx 1.24
        (2, 6),  # python3 3.11.4
        (2, 10), # git
        (2, 11), # vim
        (2, 12), # curl
        
        # workstation-02 (рабочая станция)
        (3, 6),  # python3 3.11.4
        (3, 7),  # python3 3.12.0
        (3, 10), # git
        (3, 11), # vim
        
        # dev-pc-01
        (4, 2),  # docker
        (4, 6),  # python3 3.11.4
        (4, 7),  # python3 3.12.0
        (4, 10), # git
        (4, 11), # vim
        (4, 12), # curl
        
        # dev-pc-02
        (5, 2),  # docker
        (5, 6),  # python3 3.11.4
        (5, 10), # git
        (5, 11), # vim
        
        # db-server-01
        (6, 4),  # postgresql 15.3
        (6, 5),  # postgresql 16.0
        (6, 9),  # mysql
        (6, 13), # openssl
        
        # web-server-01
        (7, 0), (7, 1),  # nginx
        (7, 2),  # docker
        (7, 4),  # postgresql 15.3
        (7, 6),  # python3 3.11.4
        (7, 8),  # redis
        
        # backup-server
        (8, 2),  # docker
        (8, 12), # curl
        (8, 13), # openssl
        
        # test-pc-03
        (9, 6),  # python3 3.11.4
        (9, 10), # git
        (9, 11), # vim
    ]
    
    # Очищаем старые установки
    ComputerPackage.objects.all().delete()
    
    count = 0
    for computer_idx, package_idx in installations:
        computer = computers[computer_idx]
        package = packages[package_idx]
        
        install_date = datetime.now() - timedelta(days=random.randint(0, 60))
        
        ComputerPackage.objects.create(
            computer=computer,
            package=package,
            install_date=install_date
        )
        count += 1
    
    print(f"\n✓ Создано {count} установок пакетов")

def main():
    print("=" * 50)
    print("Добавление тестовых данных в базу данных")
    print("=" * 50)
    print()
    
    # Очищаем старые данные (опционально)
    response = input("Очистить старые данные? (y/n): ")
    if response.lower() == 'y':
        print("\nОчистка старых данных...")
        ComputerPackage.objects.all().delete()
        Package.objects.all().delete()
        Computer.objects.all().delete()
        print("✓ Старые данные удалены\n")
    
    # Создаем компьютеры
    print("Создание компьютеров...")
    computers = create_computers()
    print()
    
    # Создаем пакеты
    print("Создание пакетов...")
    packages = create_packages()
    print()
    
    # Создаем установки
    print("Создание установок пакетов...")
    create_installations(computers, packages)
    
    print()
    print("=" * 50)
    print(f"✅ Тестовые данные успешно добавлены!")
    print(f"   - Компьютеров: {Computer.objects.count()}")
    print(f"   - Пакетов: {Package.objects.count()}")
    print(f"   - Установок: {ComputerPackage.objects.count()}")
    print("=" * 50)

if __name__ == "__main__":
    main()