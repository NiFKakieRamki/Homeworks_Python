from datetime import datetime

initial_data = """Война и мир;Лев Толстой;1869;Роман;выдана
1984;Джордж Оруэлл;1949;Антиутопия;доступна
Мастер и Маргарита;Михаил Булгаков;1967;Роман;доступна"""

with open('books.txt', 'w', encoding='utf-8') as file:
    file.write(initial_data)

print("Файл создан с текстовыми данными") 

def load_books():
    books = []

    try:
        with open('books.txt', 'r', encoding='utf-8') as file:
            for line_num, line in enumerate (file, 1):
                line = line.strip()

                if line:
                    parts = line.split(';')

                    book = {
                        'title': parts[0],
                        'author': parts[1],
                        'year': int(parts[2]),
                        'genre': parts[3],
                        'status': parts[4],
                    }

                    books.append(book)

        print(f"Загружено {len(books)} книг")

    except FileNotFoundError:
        print("Файл books.txt не найден.")
    return books


def save_books(books):
    try:
        with open('books.txt', 'w', encoding='utf-8') as file:
            for book in books:
                line = f"{book['title']};{book['author']};{book['year']};{book['genre']};{book['status']}\n"
                file.write(line)

        print(f"Сохранено {len(books)} книг")

    except Exception as e:
        print(f"Ошибка при сохранении: {e}")


def show_books(books):
    if not books:
        print("В библиотеке пока нет книг")
        return
    
    print("\n" + "=" * 60)
    print("ВСЕ КНИГИ В БИБЛИОТЕКЕ")
    print ("=" * 60)

    available_count = 0
    borrowed_count = 0

    for i, book, in enumerate(books, 1):
        if book['status'] == 'доступна':
            status_icon = "✅"
            available_count += 1
        else:
            status_icon = "🔁"
            borrowed_count += 1

        print(f"{i}. {book['title']} | {book['author']} | ({book['year']})")
        print(f"    [{book['genre']}] - {status_icon} {book['status']})")
        print("-" * 50)

    print(f"\n📊 Всего книг: {len(books)}")
    print(f"     ✅ Доступно: {available_count}") 
    print(f"     🔁 Выдано: {borrowed_count}")
    print("=" * 60)

def add_book(books):
    print("\n=== ДОБАВЛЕНИЕ НОВОЙ КНИГИ ===")
    title = input("Введите название: ").strip()
    author = input("Введите автора:  ").strip()

    current_year = datetime.now().year

    while True:
        year_input = input("Введите год издания: ").strip()

        try:
            year = int(year_input)

            if year < 1000:
                print(f"Ошибка: год не может быть меньше 1000. Попробуйте снова.")
            elif year > current_year:
                print(f"Ошибка: год не может быть больше текущего ({current_year}). Попробуйте снова")
            else:
                break

        except ValueError:
            print("Ошибка: год должен быть числом. Попробуйте снова.")

    genre = input("Введите жанр: ").strip()

    status = input("Введите статус (доступна/выдана): ").strip()

    if status not in ['доступна', 'выдана']:
        print("Некорректный статус. Установлен статус 'доступна'.")
        status = 'доступна'
    new_book = {
        'title': title,
        'author': author,
        'year': year,
        'genre': genre,
        'status': status
    }
    books.append(new_book)
    print(f"✅ Книга '{title}' успешно добавлена!")



def find_book(books):
    print("\n=== ПОИСК КНИГИ ===")
    
    while True:
        print("\nИскать по:")
        print("1. Названию")
        print("2. Автору")
        print("3. Жанру")
        print("4. Вернуться")
        
        choice = input("\nВыберите вариант (1-4): ").strip()
        
        if choice == '4':
            print("Возврат в главное меню.")
            break
        
        if choice not in ['1', '2', '3']:
            print("Некорректный выбор. Пожалуйста, введите число от 1 до 4.")
            continue
        
        query = input("Введите поисковый запрос: ").lower().strip()
        if not query:
            print("Поисковый запрос не может быть пустым.")
            continue
        
        found = []
        for book in books:
            if choice == '1' and query in book['title'].lower():
                found.append(book)
            elif choice == '2' and query in book['author'].lower():
                found.append(book)
            elif choice == '3' and query in book['genre'].lower():
                found.append(book)
        
        if found:
            print(f"\nНайдено книг: {len(found)}")
            for i, book in enumerate(found, 1):
                status_icon = "✅" if book['status'] == 'доступна' else "🔁"
                print(f"{i}. {book['title']} | {book['author']} ({book['year']}) - {status_icon}")
        else:
            print("По вашему запросу ничего не найдено.")




def manage_book_status(books):
    print("\n=== ВЫДАЧА/ВОЗВРАТ КНИГИ ===")

    show_books(books)

    try:
        choice = int(input("\nВведите номер книги для изменения статуса: ")) - 1
        if 0 <= choice < len(books):
            book = books[choice]
            if book['status'] == 'доступна':
                book['status'] = 'выдана'
                print(f"Книга '{book['title']}' выдана.")
            else:
                book['status'] = 'доступна'
                print(f"Книга '{book['title']}' возвращена.")
        else:
            print("Неверный номер книги.")
    except ValueError:
        print("Ошибка: введите число.")



def show_statistics(books):
    
    total = len(books)
    available = sum(1 for book in books if book['status'] == 'доступна')
    borrowed = total - available
    genres = {}
    for book in books:
        genres[book['genre']] = genres.get(book['genre'], 0) + 1
    print("\n=== 📊 СТАТИСТИКА БИБЛИОТЕКИ ===")
    print("-" * 30)
    print(f"Всего книг: {total}")
    print(f"Доступно: {available}")
    print(f"Выдано: {borrowed}")
    
    genre_counts = {}
    for book in books:
        genre = book['genre']
        if genre in genre_counts:
            genre_counts[genre] += 1
        else:
            genre_counts[genre] = 1

    sorted_genres = sorted(genre_counts.items(), key=lambda x: x[1], reverse=True)
    top_3_genres = sorted_genres[:3]

    print("\n🏆 Топ-3 жанра:")
    for i, (genre, count) in enumerate(top_3_genres, 1):
        print(f"{i}. {genre}: {count} книг")

    # Поиск самого старого года издания
    oldest_year = min(book['year'] for book in books)

    print(f"\n📅 Самый старый год издания: {oldest_year}")


def show_main_menu():
    print("\n" + "=" * 40)
    print("📚 МИНИ-БИБЛИОТЕКА")
    print("=" * 40)
    print("1. 📖 Показать все книги")
    print("2. ➕ Добавить книгу")
    print("3. 🔍 Найти книгу")
    print("4. 🔄 Выдать/вернуть книгу")
    print("5. 📊 Статистика")
    print("6. ❌ Выход")
    print("=" * 40)
    choice = input("Выберите действие (1-6): ")
    return choice

def main():
    print("ДОБРО ПОЖАЛОВАТЬ В БИБЛИОТЕКУ")
    print("=" * 50)


    books = load_books()
    while True:
        choice = show_main_menu()
        if choice == '1':
            show_books(books)
        elif choice == '2':
            add_book(books)
            save_books(books)
        elif choice == '3':
            find_book(books)
        elif choice == '4':
            manage_book_status(books)
            save_books(books)
        elif choice == '5':
            show_statistics(books)
        elif choice == '6':
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Пожалуйста, введите число от 1 до 6.")


if __name__ == "__main__":
    main()