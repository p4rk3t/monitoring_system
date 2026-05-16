import psycopg2
import logging
import sys
from datetime import datetime

from config import DB_CONFIG, TABLES, AGENT_CONFIG
from system_info import get_system_info

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(AGENT_CONFIG['log_file']),
        logging.StreamHandler(sys.stdout)
    ]
)

class InventoryAgent:
    def __init__(self):
        self.conn = None
        self.cursor = None
        
    def connect_db(self):
        """Подключение к базе данных"""
        try:
            self.conn = psycopg2.connect(
                host=DB_CONFIG['host'],
                port=DB_CONFIG['port'],
                database=DB_CONFIG['database'],
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password']
            )
            self.cursor = self.conn.cursor()
            logging.info("Успешное подключение к базе данных")
            return True
        except Exception as e:
            logging.error(f"Ошибка подключения к БД: {e}")
            return False
    
    def close_db(self):
        """Закрыть соединение с БД"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
    
    def update_computer(self, computer_info):
        """Обновить информацию о компьютере"""
        
        try:
            # Проверяем, существует ли компьютер
            self.cursor.execute(
                f"SELECT id FROM {TABLES['computer']} WHERE computername = %s",
                (computer_info['computername'],)
            )
            existing = self.cursor.fetchone()
            
            if existing:
                # Обновляем существующий
                computer_id = existing[0]
                query = f"""
                    UPDATE {TABLES['computer']} SET
                        ip = %s,
                        kernel = %s,
                        lastentry = %s,
                        last_reboot = %s,
                        swap_total_gb = %s,
                        swap_free_gb = %s,
                        root_total_gb = %s,
                        root_free_gb = %s,
                        disks_total_gb = %s,
                        cpu_cores = %s,
                        ram_total_mb = %s,
                        ram_free_mb = %s,
                        updated_at = CURRENT_TIMESTAMP
                    WHERE id = %s
                """
                self.cursor.execute(query, (
                    computer_info['ip'],
                    computer_info['kernel'],
                    computer_info['timestamp'],
                    computer_info['last_reboot'],
                    computer_info['swap_total_gb'],
                    computer_info['swap_free_gb'],
                    computer_info['root_total_gb'],
                    computer_info['root_free_gb'],
                    computer_info['disks_total_gb'],
                    computer_info['cpu_cores'],
                    computer_info['ram_total_mb'],
                    computer_info['ram_free_mb'],
                    computer_id
                ))
                logging.info(f"Обновлен компьютер {computer_info['computername']}")
            else:
                # Вставляем новый
                query = f"""
                INSERT INTO {TABLES['computer']} (
                    computername, ip, kernel, lastentry,
                    last_reboot, swap_total_gb, swap_free_gb,
                    root_total_gb, root_free_gb, disks_total_gb,
                    cpu_cores, ram_total_mb, ram_free_mb, created_at, updated_at
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
                RETURNING id
            """
                self.cursor.execute(query, (
                    computer_info['computername'],
                    computer_info['ip'],
                    computer_info['kernel'],
                    computer_info['timestamp'],
                    computer_info['last_reboot'],
                    computer_info['swap_total_gb'],
                    computer_info['swap_free_gb'],
                    computer_info['root_total_gb'],
                    computer_info['root_free_gb'],
                    computer_info['disks_total_gb'],
                    computer_info['cpu_cores'],
                    computer_info['ram_total_mb'],
                    computer_info['ram_free_mb']
                ))
                # Получаем ID новой записи через RETURNING (лучше, чем lastval)
                computer_id = self.cursor.fetchone()[0]
                logging.info(f"Добавлен новый компьютер {computer_info['computername']}")

            dnow = datetime.now()
            if dnow.day == 1:
                query = f"""
                    INSERT INTO {TABLES['resource_history']} (
                        computer_id,
                        timestamp,
                        root_free_gb,
                        root_total_gb,
                        ram_free_mb,
                        ram_total_mb,
                        swap_free_gb,
                        swap_total_gb
                    )
                    VALUES (%s, CURRENT_TIMESTAMP, %s, %s, %s, %s, %s, %s)
                """
                self.cursor.execute(query, (
                    computer_id,                
                    computer_info['root_free_gb'],   
                    computer_info['root_total_gb'],  
                    computer_info['ram_free_mb'],     
                    computer_info['ram_total_mb'],    
                    computer_info['swap_free_gb'],    
                    computer_info['swap_total_gb']    
                ))
                logging.info(f"Сохранена история ресурсов для computer_id={computer_id}")
                
            self.conn.commit()
            return computer_id
            
        except Exception as e:
            self.conn.rollback()
            logging.error(f"Ошибка обновления компьютера: {e}")
            return None
    


    def update_packages(self, computer_id, packages):
        """Обновить информацию о пакетах"""
        try:
            # Удаляем старые связи пакетов для этого компьютера
            self.cursor.execute(
                f"DELETE FROM {TABLES['computer_package']} WHERE computer_id = %s",
                (computer_id,)
            )
            
            # Добавляем новые пакеты
            for pkg in packages:
                # Вставляем пакет с описанием и производителем
                self.cursor.execute(f"""
                    INSERT INTO {TABLES['package']} (name, version, description, vendor)
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (name, version) 
                    DO UPDATE SET 
                        description = EXCLUDED.description,
                        vendor = EXCLUDED.vendor
                    RETURNING id
                """, (pkg['name'], pkg['version'], pkg.get('description', ''), pkg.get('vendor', '')))
                
                package_id = self.cursor.fetchone()[0]
                
                # Связываем компьютер с пакетом
                self.cursor.execute(f"""
                    INSERT INTO {TABLES['computer_package']} (computer_id, package_id, install_date, status)
                    VALUES (%s, %s, %s, %s)
                """, (computer_id, package_id, datetime.now(), 'installed'))
            
            self.conn.commit()
            logging.info(f"Обновлены пакеты для компьютера (всего: {len(packages)})")
            
        except Exception as e:
            self.conn.rollback()
            logging.error(f"Ошибка обновления пакетов: {e}")
    


    def run(self):
        """Один цикл сбора и отправки данных"""
        logging.info("Начало сбора информации о системе")
        
        # Собираем информацию
        system_info = get_system_info()
        
        # Подключаемся к БД
        if not self.connect_db():
            return False
        
        try:
            # Обновляем информацию о компьютере
            computer_id = self.update_computer(system_info)
            
            if computer_id:
                # Обновляем информацию о пакетах
                self.update_packages(computer_id, system_info['packages'])
                logging.info("Данные успешно отправлены в БД")
                return True
            else:
                logging.error("Не удалось получить ID компьютера")
                return False
                
        except Exception as e:
            logging.error(f"Ошибка при работе с БД: {e}")
            return False
        finally:
            self.close_db()

def main():
    agent = InventoryAgent()
    agent.run()

if __name__ == "__main__":
    main()
 