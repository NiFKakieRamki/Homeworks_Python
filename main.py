# # Задача 1: Анализатор текста

# def text_analyzer(text):
#     """
#     Анализирует текст и возвращает статистику.

#     Параметры:
#         text (str): анализируемый текст

#     Возвращает:
#         dict: словарь со статистикой
#     """

#     # Проверка на пустую строку
#     if not text:
#         return {
#             'total_chars': 0,
#             'total_words': 0,
#             'uppercase_count': 0,
#             'lowercase_count': 0,
#             'digit_count': 0,
#             'space_count': 0,
#             'most_common_word': 'нет слов'
#         }
    
#     # Инициализация счетчиков
#     uppercase_count = 0
#     lowercase_count = 0
#     digit_count = 0
#     space_count = 0

#     # Проходим по каждому символу в тексте
#     for char in text:
#         if char.isupper():           # Если символ — заглавная буква
#             uppercase_count += 1     # Увеличиваем счётчик заглавных букв
#         elif char.islower():         # Если символ — строчная буква
#             lowercase_count += 1     # Увеличиваем счётчик строчных букв
#         elif char.isdigit():         # Если символ — цифра
#             digit_count += 1         # Увеличиваем счётчик цифр
#         elif char.isspace():         # Если символ — пробел или табуляция
#             space_count += 1         # Увеличиваем счётчик пробелов

#     # Разбиваем текст на слова (по пробелам)
#     words = text.split()

#     # Считаем общее количество слов
#     total_words = len(words)

#     # Находим самое частое слово
#     if words:  # Если список слов не пуст
#         # С использованием Counter — инструмента для подсчёта элементов
#         from collections import Counter  # Импортируем Counter из модуля collections
#         word_counts = Counter(words)  # Создаём объект Counter, который подсчитывает частоту каждого слова
#         most_common_word = word_counts.most_common(1)[0][0]  # Находим самое частое слово

#     else:  
#         most_common_word = 'нет слов'  

#     # Возвращаем результат в виде словаря с собранной статистикой
#     return {
#         'total_chars': len(text), 
#         'total_words': total_words,  
#         'uppercase_count': uppercase_count,  
#         'lowercase_count': lowercase_count,  
#         'digit_count': digit_count,  
#         'space_count': space_count,  
#     }

# text = "Hello World! Hello Python. Python 3.9"
# result = text_analyzer(text) 
# print('Результат:') 
# for key, value in result.items(): 
#     print(f"    {key}: {value}")  












# # Задача 2: Фильтрация данных
# def filter_even(numbers):
#     result = []

#     for num in numbers:
#         if num % 2 == 0:
#             result.append(num)
    
#     return result

# def filter_odd(numbers):
#     result = []

#     for num in numbers:
#         if num % 2 != 0:
#             result.append(num)
    
#     return result

# def filter_prime(numbers):
#     result = []

#     for num in numbers:
#         if num < 2:
#             continue

#         if num == 2:
#             result.append(2)
#             continue

#         is_prime = True

#         for i in range(2, num):
#             if num % i == 0:
#                 is_prime = False
#                 break

#         if is_prime:
#             result.append(num)

#     return result


# def filter_by_range(numbers, start, end):
#     result = []

#     for num in numbers:
#         if start <= num <= end:
#             result.append(num)

#     return result

# def filter_by_condition(numbers, condition_func):
#     result = []
#     for num in numbers:
#         if condition_func(num):
#             result.append(num)
#     return result

# def calculate_statistics(numbers):
#     if not numbers:  
#         return {
#             "min": None,
#             "max": None,
#             "average": None,
#             "sum": 0,
#             "unique_count": 0
#         }
    
#     min_val = min(numbers)  
#     max_val = max(numbers)  
#     total_sum = sum(numbers)  
#     average = total_sum / len(numbers)  
#     unique_count = len(set(numbers)) 
    
#     return {
#         "min": min_val,
#         "max": max_val,
#         "average": round(average, 2), 
#         "sum": total_sum,
#         "unique_count": unique_count
#     }

# numbers = [12, 7, 23, 4, 19, 8, 11, 15]

# print("Четные:", filter_even(numbers))
# print("Простые:", filter_prime(numbers))
# print("В диапазоне 10-20:", filter_by_range(numbers, 10, 20))












# Задача 3: Анализатор продаж
import random
from datetime import datetime, timedelta

# sales = [
#     {
#         'date': '2024-01-01',
#         'product': 'Ноутбук',
#         'category': 'Электроника',
#         'price': 75000,
#         'quantity': 2,
#         'seller': 'Иванов'
#     },
#     # ... ещё записи
# ]

def total_revenue(sales):
    return sum(item['price'] * item['quantity'] for item in sales)

def best_selling_product(sales):
    product_counts = {}
    for item in sales:
        product = item['product']
        quantity = item['quantity']
        product_counts[product] = product_counts.get(product, 0) + quantity
    return max(product_counts, key=product_counts.get)

def best_seller(sales):
    seller_revenue = {}
    for item in sales:
        seller = item['seller']
        revenue = item['price'] * item['quantity']
        seller_revenue[seller] = seller_revenue.get(seller, 0) + revenue
    return max(seller_revenue, key=seller_revenue.get)

def sales_by_category(sales):
    category_revenue = {}
    for item in sales:
        category = item['category']
        revenue = item['price'] * item['quantity']
        category_revenue[category] = category_revenue.get(category, 0) + revenue
    return category_revenue

def daily_sales(sales):
    daily_revenue = {}
    for item in sales:
        date = item['date']
        revenue = item['price'] * item['quantity']
        daily_revenue[date] = daily_revenue.get(date, 0) + revenue
    return daily_revenue

def add_sale(sales, new_sale):

    required_fields = ['date', 'product', 'category', 'price', 'quantity', 'seller']
    for field in required_fields:
        if field not in new_sale:
            raise ValueError(f'Отсутствует поле {field}')
    
    if not isinstance(new_sale['price'], (int, float)) or new_sale['price'] < 0:
        raise ValueError('Цена должна быть положительным числом')
    if not isinstance(new_sale['quantity'], int) or new_sale['quantity'] <= 0:
        raise ValueError('Количество должно быть положительным целым числом')
    
    sales.append(new_sale)

def generate_report(sales, start_date, end_date):
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    
    filtered_sales = [
        item for item in sales
        if start <= datetime.strptime(item['date'], '%Y-%m-%d') <= end
    ]
    
    report = {
        'total_revenue': total_revenue(filtered_sales),
        'best_selling_product': best_selling_product(filtered_sales),
        'best_seller': best_seller(filtered_sales),
        'sales_by_category': sales_by_category(filtered_sales),
        'daily_sales': daily_sales(filtered_sales),
        'number_of_sales': len(filtered_sales)
    }
    return report

import random
from datetime import datetime, timedelta

def generate_sample_data(num_records):
    
    products = ['Ноутбук', 'Смартфон', 'Планшет', 'Наушники', 'Мышь', 'Клавиатура']
    categories = ['Электроника', 'Аксессуары']
    sellers = ['Иванов', 'Петров', 'Сидоров', 'Малахов', 'Пупкин']
    
    
    start_date = datetime(2025, 1, 1)
    
    sales = []
    for _ in range(num_records):
        
        date = (start_date + timedelta(days=random.randint(0, 30))).strftime('%Y-%m-%d')
        
        
        product = random.choice(products)
        category = random.choice(categories)
        
       
        if product in ['Ноутбук', 'Смартфон']:
            price = random.randint(50000, 100000)
        else:
            price = random.randint(1000, 10000)
        
        
        quantity = random.randint(1, 5)
        
        
        seller = random.choice(sellers)
        
    
        sale = {
            'date': date,
            'product': product,
            'category': category,
            'price': price,
            'quantity': quantity,
            'seller': seller
        }
        sales.append(sale)
    
    return sales


sales = [
    {'date': '2024-01-01', 'product': 'Ноутбук', 'category': 'Электроника', 
     'price': 75000, 'quantity': 2, 'seller': 'Иванов'},
    {'date': '2024-01-01', 'product': 'Мышь', 'category': 'Электроника', 
     'price': 1500, 'quantity': 5, 'seller': 'Петров'},
    # ...
]

print(f"Общая выручка: {total_revenue(sales)} руб.")
print(f"Лучший товар: {best_selling_product(sales)}")
print(f"Лучший продавец: {best_seller(sales)}")