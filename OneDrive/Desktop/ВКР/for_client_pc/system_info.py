import os
import platform
import subprocess
import socket
from datetime import datetime

def get_hostname():
    """Получить имя компьютера"""
    return socket.gethostname()

def get_ip_address():
    """Получить IP адрес"""
    try:
        # Получаем IP через hostname
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        return ip
    except:
        return "0.0.0.0"

def get_kernel_version():
    """Получить версию ядра"""
    return platform.release()

def get_cpu_cores():
    """Получить количество ядер CPU"""
    return os.cpu_count()

def get_ram_info():
    """Получить информацию о RAM (Linux)"""
    try:
        result = subprocess.run(['free', '-m'], capture_output=True, text=True)
        lines = result.stdout.strip().split('\n')
        for line in lines:
            if 'Mem:' in line:
                parts = line.split()
                total = int(parts[1])
                free = int(parts[3])
                return {'total_mb': total, 'free_mb': free}
    except:
        pass
    return {'total_mb': None, 'free_mb': None}

def get_disk_info():
    """Получить информацию о корневом разделе (Linux)"""
    try:
        statvfs = os.statvfs('/')
        total_bytes = statvfs.f_frsize * statvfs.f_blocks
        free_bytes = statvfs.f_frsize * statvfs.f_bfree
        total_gb = total_bytes // (1024**3)
        free_gb = free_bytes // (1024**3)
            
        return {
            'total_gb': total_gb,
            'free_gb': free_gb,
        }
    except:
        return {'total_gb': None, 'free_gb': None}

def get_swap_info():
    """Получить информацию о swap (Linux)"""
    try:
        result = subprocess.run(['free', '-g'], capture_output=True, text=True)
        lines = result.stdout.strip().split('\n')
        for line in lines:
            if 'Swap:' in line:
                parts = line.split()
                total = int(parts[1])
                free = int(parts[3])
                return {'total_gb': total, 'free_gb': free}
    except:
        pass
    return {'total_gb': None, 'free_gb': None}

def get_total_disk_size():
    """Получить общий объем всех дисков (Linux)"""
    try:
        result = subprocess.run(['df', '--total', '-BG'], capture_output=True, text=True)
        lines = result.stdout.strip().split('\n')
        for line in lines:
            if 'total' in line:
                parts = line.split()
                total_gb = int(parts[1].replace('G', ''))
                return total_gb
    except:
        pass
    return None

def get_installed_packages():
    """Получить список установленных пакетов с описанием и производителем (Linux RPM)"""
    packages = []
    try:
        if os.path.exists('/usr/bin/rpm'):
            # Запрашиваем больше информации: имя, версию, описание, производителя
            result = subprocess.run([
                'rpm', '-qa', '--queryformat', 
                '%{NAME}|%{VERSION}|%{SUMMARY}|%{VENDOR}\n'
            ], capture_output=True, text=True)
            
            for line in result.stdout.strip().split('\n'):
                if line:
                    parts = line.split('|')
                    if len(parts) >= 4:
                        packages.append({
                            'name': parts[0],
                            'version': parts[1],
                            'description': parts[2][:500] if parts[2] else '',  
                            'vendor': parts[3] if parts[3] else ''
                        })
        elif os.path.exists('/usr/bin/dpkg'):
            # Для Debian/Ubuntu
            result = subprocess.run([
                'dpkg-query', '-f', '${Package}|${Version}|${Description}|${Maintainer}\n', '-W'
            ], capture_output=True, text=True)
            
            for line in result.stdout.strip().split('\n'):
                if line:
                    parts = line.split('|')
                    if len(parts) >= 4:
                        packages.append({
                            'name': parts[0],
                            'version': parts[1],
                            'description': parts[2][:500] if parts[2] else '',
                            'vendor': parts[3] if parts[3] else ''
                        })
    except Exception as e:
        print(f"Ошибка при получении списка пакетов: {e}")
    
    return packages

def get_last_reboot():
    """Получить время последней перезагрузки (Linux)"""
    try:
        with open('/proc/uptime', 'r') as f:
            uptime_seconds = float(f.readline().split()[0])
        from datetime import timedelta
        last_reboot = datetime.now() - timedelta(seconds=uptime_seconds)
        return last_reboot
    except:
        return None

def get_system_info():
    """Собрать полную информацию о системе"""
    ram = get_ram_info()
    disk = get_disk_info()
    swap = get_swap_info()
    
    info = {
        'computername': get_hostname(),
        'ip': get_ip_address(),
        'kernel': get_kernel_version(),
        'cpu_cores': get_cpu_cores(),
        'ram_total_mb': ram['total_mb'],
        'ram_free_mb': ram['free_mb'],
        'root_total_gb': disk['total_gb'],
        'root_free_gb': disk['free_gb'],
        'swap_total_gb': swap['total_gb'],
        'swap_free_gb': swap['free_gb'],
        'disks_total_gb': get_total_disk_size(),
        'last_reboot': get_last_reboot(),
        'packages': get_installed_packages(),
        'timestamp': datetime.now()
    }
    
    return info

if __name__ == "__main__":
    # Тестовый запуск
    import json
    info = get_system_info()
    print(json.dumps(info, indent=2, default=str))