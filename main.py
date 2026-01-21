
# # Задача 1. Простой калькулятор

# def simple_calculator():

#     """Простой калькулятор: принимает два числа и операцию, выводит результат."""

#     try:
#         num1 = float(input("Введите первое число: "))
        
#         num2 = float(input("Введите второе число: "))
        
#         operation = input("Введите операцию (+, -, *, /): ").strip()
        
#         if operation == '+':
#             result = num1 + num2
#         elif operation == '-':
#             result = num1 - num2
#         elif operation == '*':
#             result = num1 * num2
#         elif operation == '/':
#             if num2 == 0:
#                 print("Ошибка: деление на ноль!")
#                 return
#             result = num1 / num2
#         else:
#             print("Ошибка: неизвестная операция")
#             return
        
#         print(f"Результат: {result}")
        
#     except ValueError:
#         print("Ошибка: введено не число!")
#     except Exception as e:
#         print(f"Произошла ошибка: {e}")



# # Задача 2. Анализатор списка чисел

# numbers_str = input("Введите целые числа через пробел: ")

# numbers_list = numbers_str.split()
# numbers = []
# even_count = 0
# positive_count = 0

# for x in numbers_list:
#     try:
#         number = int(x)
#         numbers.append(number)

#         if number % 2 == 0:
#             even_count += 1

#         if number > 0:
#             positive_count += 1

#     except ValueError:
#         print(f"Ошибка: '{x}' не является целым числом. Пропускаем.")
    

# if len(numbers) == 0:
#     print("Вы не ввели ни одного числа!")
# else:
#     sum_numbers = sum(numbers)
#     avg_numbers = sum_numbers / len(numbers)
#     max_number = max(numbers)
#     min_number = min(numbers)  
#     sorted_numbers = sorted(numbers)


# print("\nРезультаты анализа:")
# print("Список чисел:", numbers)
# print(f"Сумма всех чисел: {sum_numbers}")
# print(f"Среднее значение: {avg_numbers:.2f}")
# print(f"Максимальное число: {max_number}")
# print(f"Минимальное число: {min_number}")
# print(f"Количество чётных чисел: {even_count}")
# print(f"Количество положительных целых чисел: {positive_count}")
# print(f"Сортированный список: {sorted_numbers}")


# Задача 3. Конвертер температуры

def celsius_to_fahrenheit(c):
    """Конвертирует Цельсии в Фаренгейты"""
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    """Конвертирует Фаренгейты в Цельсии"""
    return (f - 32) * 5/9

def format_temperature(temp):
    """Форматирует температуру: убирает дробную часть, если она нулевая"""
    if temp == int(temp):
        return str(int(temp))
    else:
        return f"{temp:.2f}"


print("Конвертер температуры")
print("1. Цельсий → Фаренгейт")
print("2. Фаренгейт → Цельсий")
print("0. Выход")

while True:
    try:
        choice = input("Выберите вариант (0, 1 или 2): ").strip()
            
        if choice == '0':
            print("До свидания!")
            break
            
        choice = int(choice)
        if choice not in (1, 2):
            print("Ошибка: введите 0, 1 или 2.")
            continue

    except ValueError:
        print("Ошибка: введите число (0, 1 или 2).")
        continue

    while True:
        try:
            temp = float(input("Введите температуру: "))
            break
        except ValueError:
            print("Ошибка: введите корректное число.")

    if choice == 1:
        result = celsius_to_fahrenheit(temp)
        temp_str = format_temperature(temp)
        result_str = format_temperature(result)
        print(f"{temp_str} °C = {result_str} °F")
    else:
        result = fahrenheit_to_celsius(temp)
        temp_str = format_temperature(temp)
        result_str = format_temperature(result)
        print(f"{temp_str} °F = {result_str} °C")

    print()  


