class Movie:
    """
    Атрибуты:
        title - название фильма (строка)
        director - режиссер (строка)
        year - год выпуска (целое число, от 1888 до 2024)
        genre - жанр (строка: "комедия", "драма", "боевик", "фантастика", "ужасы")
        rating - рейтинг фильма от пользователя (число от 1 до 10, по умолчанию None)
    """

    def __init__(self, title, director, year, genre):
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre
        self.rating = None  

    def set_rating(self, rating):
        if 1 <= rating <= 10:
            self.rating = rating
        else:
            raise ValueError("Рейтинг должен быть от 1 до 10")

    def is_high_rated(self):
        return self.rating is not None and self.rating >= 8

    def __str__(self):
        rating_str = f"★ {self.rating}" if self.rating is not None else ""
        return f"{self.title} ({self.year}) - {self.director} [{self.genre}] {rating_str}"



class MovieCollection:
    """
        name - название коллекции (строка)
        movies - список объектов Movie
    """

    def __init__(self, name):
        self.name = name
        self.movies = [] 

    def add_movie(self, movie):
        self.movies.append(movie)

    def remove_movie(self, title):

        if not self.movies:
            print("Список фильмов пуст.")
            return False
        
        if not title or not title.strip():
            print("Название фильма не указано.")
            return False

        for i, movie in enumerate(self.movies):
            if movie.title.strip().lower() == title.lower():
                del self.movies[i]
                print(f"Фильм '{title}' удалён.")
                return True
        print(f"Фильм '{title}' не найден в коллекции.")
        return False

    def get_movie_by_title(self, title):

        if not self.movies:
            print("Список фильмов пуст.")
            return None

        if not title or not title.strip():
            print("Название фильма не указано.")
            return None

        for movie in self.movies:
            if movie.title.strip().lower() == title.lower():
                return movie
        
        print(f"Фильм '{title}' не найден.")
        return None

    def rate_movie(self, title, rating):
        movie = self.get_movie_by_title(title)
        if movie:
            movie.set_rating(rating)
            return True
        return False  

    def get_top_movies(self, limit=5):
        rated_movies = [m for m in self.movies if m.rating is not None]
        sorted_movies = sorted(rated_movies, key=lambda m: m.rating, reverse=True)
        return sorted_movies[:limit]

    def get_movies_by_genre(self, genre):

        if not genre or not isinstance(genre, str) or not genre.strip():
            return []
    
        search_genre = genre.strip().lower()
    
        result = [
            movie for movie in self.movies
            if movie.genre and movie.genre.strip().lower() == search_genre
        ]

        if result:
            print(f"😎 Фильмы в жанре '{genre}':")
            for movie in result:
                print(f"  • {movie.title} ({movie.year}) — рейтинг: {movie.rating if movie.rating else 'не оценён'}")
        else:
            print(f"😐 Фильмов в жанре '{genre}' не найдено.")


    def get_stats(self):
        total_movies = len(self.movies)
        rated_movies = [m for m in self.movies if m.rating is not None]
        rated_count = len(rated_movies)

        average_rating = (
            sum(m.rating for m in rated_movies) / rated_count
            if rated_count > 0
            else 0
        )

        genre_count = {}
        for movie in self.movies:
            genre_count[movie.genre] = genre_count.get(movie.genre, 0) + 1
        most_common_genre = (
            max(genre_count, key=genre_count.get) if genre_count else None
        )

        high_rated_count = sum(1 for m in self.movies if m.is_high_rated())

        return {
            "total_movies": total_movies,
            "rated_movies": rated_count,
            "average_rating": round(average_rating, 2),
            "most_common_genre": most_common_genre,
            "high_rated_count": high_rated_count,
        }

    def __str__(self):
        movies_str = "\n".join(str(movie) for movie in self.movies)
        return f"Коллекция: {self.name}\nФильмы:\n{movies_str}"
    
# Создаем коллекцию
my_collection = MovieCollection("Мои любимые фильмы")

# Создаем фильмы
film1 = Movie("Начало", "Кристофер Нолан", 2010, "фантастика")
film2 = Movie("Крестный отец", "Фрэнсис Форд Коппола", 1972, "драма")

# Добавляем в коллекцию
my_collection.add_movie(film1)
my_collection.add_movie(film2)

# Оцениваем фильмы
my_collection.rate_movie("Начало", 9)
my_collection.rate_movie("Крестный отец", 10)

# Получаем статистику
stats = my_collection.get_stats()
print(f"Всего фильмов: {stats['total_movies']}")
print(f"Средний рейтинг: {stats['average_rating']}")

# Ищем фильмы по жанру
fantasy_movies = my_collection.get_movies_by_genre("фантастика")
fantasy_movies = my_collection.get_movies_by_genre("комедия")