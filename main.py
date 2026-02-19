from datetime import datetime, timedelta
import os

DIARY_FILE = 'mood_diary.txt'

def get_date():
    """
    Запрос даты у пользователя (по умолчанию - сегодняшняя)

    """
    date_input = input("Введите дату (Enter для сегодня): ")
    if date_input.strip() == "":
        return datetime.now().strftime("%Y-%m-%d")
    else:
        return date_input
    
def get_mood():
    """
    Запрос настроения (1-5)

    """
    while True:
        try:
            mood = int(input("настроение (1-5): "))
            if 1 <= mood <= 5:
                return mood
            else:
                print("Пожалуйста, введите число от 1 до 5")
        except ValueError:
            print("Пожалуйста, введите число")

def get_description():
    """
    Запрос описания дня

    """
    return input("Опишите день: ")

def save_record(date, mood,  description):
    """
    Сохранение записи в файл

    """
    with open(DIARY_FILE, 'a', encoding='utf-8') as file:
        file.write(f"[{date}] Настроение: {mood}/5\n")
        file.write(f"{description}\n\n")

    print("Запись сохранена")

def load_records():
    """
    Загрузка записей из файла

    """
    if not os.path.exists(DIARY_FILE):
        return []
    
    with open(DIARY_FILE, 'r', encoding='utf-8') as file:
        return file.readlines()
    

def show_week_stats():
    """
    Показ статистики за неделю

    """
    records = load_records()
    week_moods = []
    today = datetime.now()
    week_start = today - timedelta(days=7)

    for line in records:
        if line.strip() and line == '[':
            date_str = line[1:11]
            date = datetime.strptime(date_str, "%Y-%m-%d")
            if week_start <= date <= today:
                mood_line = next((l for l in records[records.index(line):] if "Настроение" in l), None)
                if mood_line:
                    mood = int(mood_line.split()[1].split('/')[0])
                    week_moods.append(mood)

    if week_moods:
        avg_mood = sum(week_moods) / len(week_moods)
        print(f"\nСтатистика за неделю: ")
        print(f"Среднее настроение: {avg_mood:.1f}")
    else:
        print("\nнет записей за последнюю неделюю")

def find_happiest_day():
    """Поиск самого счастливого дня"""
    records = load_records()
    best_mood = 0
    best_date = None

    for line in records:
        if line.strip() and line == '[':
            date_str = line[1:11]  
          
            mood_line = next((l for l in records[records.index(line):] if "Настроение" in l), None)

            if mood_line:
                mood = int(mood_line.split()[1].split('/')[0])
                if mood > best_mood:
                    best_mood = mood
                    best_date = date_str

    if best_date:
        print(f"Самый счастливый день: {best_date} ({best_mood}/5)")
    else:
        print("Нет записей для анализа.")

def main():
    print("=== ДНЕВНИК НАСТРОЕНИЯ ===")

    date = get_date()
    mood = get_mood()
    description = get_description()

    save_record(date, mood, description)

    while True:
        answer = input("Хотите добавить ещё запись? (да/нет): ").lower().strip()
        if answer in ('да', 'д'):
            date = get_date()
            mood = get_mood()
            description = get_description()
            save_record(date, mood, description)
        elif answer in ('нет', 'н'):
            break
        else:
            print("Пожалуйста, введите 'да' или 'нет'")

    show_week_stats()
    find_happiest_day()

if __name__ == "__main__":
    main()
