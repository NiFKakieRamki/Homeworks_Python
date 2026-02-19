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
        time = base_time + timedelta(minutes=i * 2)
        ip = f"192.168.1.{random.randint(1, 50)}"
        method = random.choice(methods)
        path = random.choice(paths)
        status = random.choice(status_codes)
        size = random.randint(100, 5000)
        agent = random.choice(user_agents)
        
        f.write(f'[{time.strftime("%Y-%m-%d %H:%M:%S")}] {ip} - {method} "{path}" {status} {size} "{agent}"\n')

def analyze_server_logs(log_file):
    stats = {
        'total_requests': 0,
        'requests_by_method': {},
        'requests_by_status': {},
        'top_ips': [],
        'errors_4xx_5xx': 0,
        'busiest_hour': '',
        'largest_response':0
    }

    ip_count = {}
    hour_count = {}

    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
        
            parts = line.strip().split(' ')

            time_str = parts[0][1:-1]
            hour = time_str.split()[1].split(':')[0]
            hour_count[hour] = hour_count.get(hour, 0) + 1

            ip = parts[1]
            ip_count[ip] = ip_count.get(ip, 0) + 1    

            method = parts[3]
            stats['requests_by_method'][method] = stats['requests_by_method'].get(method, 0) + 1

            status = int(parts[5])
            stats['requests_by_status'][status] = stats['requests_by_status'].get(status, 0) + 1
            if 400 <= status < 600:
                stats['errors_4xx_5xx'] += 1

            size = int(parts[6])
            if size > stats['largest_response']:
                stats['largest_response'] = size

            stats['total_requests'] += 1

    stats['top_ips'] = sorted(ip_count.items(), key=lambda x: x[1], reverse=True)[:5]

    if hour_count:
        busiest_hour = max(hour_count, key=hour_count.get)
        stats['busiest_hour'] = f"{busiest_hour}:00-{int(busiest_hour)+1}:00 ({hour_count[busiest_hour]} запросов)"

    return stats

def generate_log_report(stats):
    print("=== ОТЧЁТ ПО ЛОГАМ СЕРВЕРА ===\n")
    
    print("📊 Общая статистика:")
    print(f"Всего запросов: {stats['total_requests']}")
    error_percent = (stats['errors_4xx_5xx'] / stats['total_requests']) * 100 if stats['total_requests'] > 0 else 0
    print(f"Ошибочных запросов (4xx/5xx): {stats['errors_4xx_5xx']} ({error_percent:.1f}%)")
    print(f"Максимальный размер ответа: {stats['largest_response']} байт\n")
    
    print("🔍 Распределение по методам:")
    for method, count in stats['requests_by_method'].items():
        percent = (count / stats['total_requests']) * 100
        print(f"{method}: {count} запросов ({percent:.1f}%)")
    print()
    
    print("📈 Коды ответов:")
    for status, count in stats['requests_by_status'].items():
        percent = (count / stats['total_requests']) * 100
        print(f"{status}: {count} ({percent:.1f}%)")
    print()
    
    print("🌐 Топ-5 IP‑адресов:")
    for ip, count in stats['top_ips']:
        print(f"{ip}: {count} запросов")
    print()
    
    print("⏰ Самый загруженный час:")
    print(stats['busiest_hour'])

def find_requests_by_ip(log_file, target_ip):
    results = []
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            if target_ip in line.split()[1]:
                results.append(line.strip())
    return results

def find_error_requests(log_file):
    errors = []
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 6:
                status = int(parts[5])
                if 400 <= status < 600:
                    errors.append(line.strip())
    return errors

def find_most_popular_path(log_file):
    path_count = {}
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split('"')
            if len(parts) >= 2:
                path = parts[1]  # путь внутри кавычек
                path_count[path] = path_count.get(path, 0) + 1
    
    if path_count:
        most_popular = max(path_count, key=path_count.get)
        return most_popular, path_count[most_popular]
    return None, 0
