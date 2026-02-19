Задание: Анализатор логов веб-сервера

Описание
У вас есть файл логов веб-сервера server.log. Каждая строка содержит информацию об одном запросе в формате:
[ВРЕМЯ] IP_АДРЕС - МЕТОД "ПУТЬ" КОД_ОТВЕТА РАЗМЕР_ОТВЕТА "USER_AGENT"
Пример строки:
[2026-01-23 14:23:45] 192.168.1.1 - GET "/index.html" 200 1432 "Mozilla/5.0"

Требования
Часть 1: Подготовка данных
Создайте файл server.log с тестовыми данными (минимум 20 записей):

Используйте данный код, для генерации случайных записей в файл

# Код для генерации тестовых логов
import random
from datetime import datetime, timedelta

methods = ['GET', 'POST', 'PUT', 'DELETE']
paths = ['/index.html', '/api/users', '/api/products', '/admin', '/login', '/static/style.css']
status_codes = [200, 201, 304, 400, 401, 403, 404, 500]
user_agents = [
    'Mozilla/5.0 (Windows NT 10.0)',
    'Chrome/120.0.0.0 Safari/537.36',
    'Python-requests/2.31.0',
    'curl/7.88.1'
]

with open('server.log', 'w', encoding='utf-8') as f:
    base_time = datetime(2024, 3, 15, 10, 0, 0)
    for i in range(25):
        time = base_time + timedelta(minutes=i*2)
        ip = f"192.168.1.{random.randint(1, 50)}"
        method = random.choice(methods)
        path = random.choice(paths)
        status = random.choice(status_codes)
        size = random.randint(100, 5000)
        agent = random.choice(user_agents)
        
        f.write(f'[{time.strftime("%Y-%m-%d %H:%M:%S")}] {ip} - {method} "{path}" {status} {size} "{agent}"\n')

Часть 2: Анализ логов
Напишите функцию analyze_server_logs(log_file), которая:
1. Читает файл логов
2. Возвращает словарь со статистикой
{
    'total_requests': 0,           # Общее количество запросов
    'requests_by_method': {},      # Запросы по HTTP-методам
    'requests_by_status': {},      # Запросы по кодам ответа
    'top_ips': [],                 # Топ-5 IP-адресов по запросам
    'errors_4xx_5xx': 0,           # Количество ошибочных запросов (4xx, 5xx)
    'busiest_hour': '',            # Самый загруженный час
    'largest_response': 0          # Максимальный размер ответа
}

Часть 3: Вывод отчета
Напишите функцию generate_log_report(stats), которая красиво выводит отчет
=== ОТЧЕТ ПО ЛОГАМ СЕРВЕРА ===

📊 Общая статистика:
Всего запросов: 25
Ошибочных запросов (4xx/5xx): 8 (32.0%)
Максимальный размер ответа: 4987 байт

🔍 Распределение по методам:
GET: 12 запросов (48.0%)
POST: 8 запросов (32.0%)
DELETE: 3 запросов (12.0%)
PUT: 2 запросов (8.0%)

📈 Коды ответов:
200: 15 (60.0%)
404: 5 (20.0%)
500: 3 (12.0%)
...

🌐 Топ-5 IP-адресов:
192.168.1.23: 5 запросов
192.168.1.15: 4 запроса
...

⏰ Самый загруженный час: 14:00-15:00 (8 запросов)

Часть 4: Дополнительные функции
Необходимо реализовать:
1. Поиск всех запросов с определенным IP
2. Поиск всех запросов с ошибками (4xx, 5xx)
3. Определение самого популярного пути (URL)