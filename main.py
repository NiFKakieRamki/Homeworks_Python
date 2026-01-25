import random
import time

statistics = []

def generate_hint(secret: int, guess: int):
    """
    Формирует подсказку:
        1 "Горячо!" если разница <= 5
        2 "Тепло" если разница <= 15
        3 "Холодно" если разница > 15
        4 Плюс "больше" или "меньше"

    Параметры:
        secret: загаданное число
        guess: число пользователя

    """
    diff = abs(secret - guess)
    
    if diff == 0:
        return "Угадали!"
    
    if diff <= 5:
        heat = "Горячо!"
    elif diff <= 15:
        heat = "Тепло"
    else:
        heat = "Холодно"
    
    direction = "больше" if guess < secret else "меньше"
    
    return f"{heat} (Загаданное число {direction})"

def calculate_score(attempts: int, time_taken: float):
    """
    Вычисляет очки:
        1 Максимум 100 очков
        2 Минус 10 очков за каждую попытку
        3 Бонус за быструю победу (если время ≤ 30 с): до 10 очков

    Параметры:
        attempts: количество попыток
        time_taken: время, затраченное на игру

    """
    base_score = 100 - attempts * 10
    bonus = 0
    
    if time_taken <= 30:
        bonus = 10
    else:
        bonus = 0 
    
    total_score = base_score + bonus
    return max(total_score, 0)  

def play_game(min_val: int = 1, max_val: int = 100):
    """
    Основная логика игры: пользователь угадывает число.
    """
    secret = random.randint(min_val, max_val)
    attempts = 0
    start_time = time.time()
    
    print(f"\nЯ загадал число от {min_val} до {max_val}. Попробуйте угадать!")
    
    while True:
        try:
            guess = int(input("Ваше число: "))
            
            if guess < min_val or guess > max_val:
                print(f"Введите число от {min_val} до {max_val}.")
                continue
                
            attempts += 1
            
            if guess == secret:
                end_time = time.time()
                time_taken = end_time - start_time
                score = calculate_score(attempts, time_taken)
                
                print(f"✅ Победа! Вы угадали {secret} за {attempts} попыток.")
                print(f"Время: {time_taken:.1f} с. Очки: {score}.")
                
                statistics.append({
                    'attempts': attempts,
                    'time': time_taken,
                    'score': score,
                    'range': (min_val, max_val),
                    'won': True
                })
                break
            else:
                hint = generate_hint(secret, guess)
                print(f"👉 {hint}")
                
        except ValueError:
            print("❌ Введите целое число.")

def computer_guess(min_val: int = 1, max_val: int = 100):
    """
    Режим: пользователь загадывает, компьютер отгадывает (бинарный поиск).
    """
    print(f"\nЗагадайте число от {min_val} до {max_val}. Я буду угадывать!")
    print("Отвечайте: 'меньше', 'больше' или 'угадал'.")
    
    low, high = min_val, max_val
    attempts = 0
    
    while low <= high:
        guess = (low + high) // 2
        attempts += 1
        print(f"Мой вариант: {guess}")
        
        feedback = input("Ваш ответ: ").strip().lower()
        
        if feedback == "угадал":
            print(f"✅ Я угадал за {attempts} попыток!")
            statistics.append({
                'attempts': attempts,
                'time': None,
                'score': None,
                'range': (min_val, max_val),
                'won': True,
                'mode': 'computer'
            })
            break
        elif feedback == "больше":
            low = guess + 1
        elif feedback == "меньше":
            high = guess - 1
        else:
            print("Введите 'меньше', 'больше' или 'угадал'.")

def show_statistics():
    """
    Показывает статистику игр.
    """
    if not statistics:
        print("📊 Статистика пуста. Сыграйте хотя бы одну игру.")
        return
    
    total = len(statistics)
    wins = sum(1 for g in statistics if g['won'])
    avg_attempts = sum(g['attempts'] for g in statistics) / total
    valid_times = [g['time'] for g in statistics if g['time'] is not None]
    avg_time = sum(valid_times) / len(valid_times) if valid_times else 0
    
    print("\n" + "="*40)
    print("📊 СТАТИСТИКА ИГР")
    print("="*40)
    print(f"Всего игр: {total}")
    print(f"Побед: {wins} ({wins/total*100:.1f}%)")
    print(f"Средние попытки: {avg_attempts:.1f}")
    print(f"Среднее время: {avg_time:.1f} с" if avg_time > 0 else "Время: н/д")
    
    user_games = [g for g in statistics if 'mode' not in g]
    if user_games:
        max_score = max(g['score'] for g in user_games)
        print(f"Максимальный счёт: {max_score} очков")

def select_difficulty():
    """
    Выбор уровня сложности.
    """
    print("\nВыберите уровень сложности:")
    print("1. Лёгкий (1–50)")
    print("2. Средний (1–100)")
    print("3. Сложный (1–200)")
    
    choice = input("Номер уровня (1–3): ").strip()
    
    if choice == "1":
        return 1, 50
    elif choice == "2":
        return 1, 100
    elif choice == "3":
        return 1, 200
    else:
        print("⚠️ Неверный выбор. Выбран средний уровень.")
        return 1, 100

def main():
    """
    Главное меню игры.
    """
    print("👋 Добро пожаловать в «Угадай число»!")
    
    while True:
        print("\n" + "-"*30)
        print("МЕНЮ")
        print("-"*30)
        print("1. Играть (компьютер загадывает)")
        print("2. Играть (Вы загадываете)")
        print("3. Статистика")
        print("4. Выход")
        
        choice = input("\nВаш выбор (1–4): ").strip()
        
        if choice == "1":
            min_val, max_val = select_difficulty()
            play_game(min_val, max_val)
        elif choice == "2":
            min_val, max_val = select_difficulty()
            computer_guess(min_val, max_val)
        elif choice == "3":
            show_statistics()
        elif choice == "4":
            print("👋 До свидания!")
            break
        else:
            print("⚠️ Неверный ввод. Попробуйте снова.")

if __name__ == "__main__":
    main()