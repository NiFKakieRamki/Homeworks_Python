import math

players = {
    1: {"name": "Алексей", "rating": 1000, "matches": 0},
    2: {"name": "Мария", "rating": 1000, "matches": 0},
    3: {"name": "Дмитрий", "rating": 1000, "matches": 0}
}

K = 32

def add_player(name, rating=1000, matches=0):
    """
    Добавляет нового игрока в систему.

    """
    if players:  
        new_id = max(players.keys()) + 1
    else: 
        new_id = 1
    
    players[new_id] = {
        "name": name,
        "rating": rating,
        "matches": matches
    }
    
    return new_id

def get_rating_delta(rating_a, rating_b, result):
    """
    Рассчитывает изменение рейтинга игрока A по системе ELO.
    
    """

    if rating_a < 0 or rating_b < 0:
        raise ValueError("Рейтинги должны быть неотрицательными")
    if not (0 <= result <= 1):
        raise ValueError("Результат должен быть 0 (поражение), 0.5 (ничья) или 1 (победа)")

    E = 1 / (1 + 10 ** ((rating_b - rating_a) / 400))
    
    Change = K * (result - E)
    
    return round(Change)

def register_match(p1_id, p2_id, winner):
    """
    Регистрирует результат матча и обновляет рейтинги игроков.
    
    """
    player_a = players[p1_id]
    player_b = players[p2_id]

    if winner == 1:
        result_a, result_b = 1, 0
    elif winner == 2:
        result_a, result_b = 0, 1
    else:
        result_a, result_b = 0.5, 0.5

    delta_a = get_rating_delta(player_a["rating"], player_b["rating"], result_a)
    delta_b = get_rating_delta(player_b["rating"], player_a["rating"], result_b)

    player_a["rating"] += delta_a
    player_b["rating"] += delta_b
    player_a["matches"] += 1
    player_b["matches"] += 1

    print(f"Рейтинг игрока {player_a['name']} изменился на {delta_a:+d}")
    print(f"Рейтинг игрока {player_b['name']} изменился на {delta_b:+d}")

    
def show_leaderboard():
    """
    Выводит таблицу лидеров, от большего к меньшему
    """
    print("\n--- Таблица лидеров ---")
    
    sorted_players = sorted(players.items(), key=lambda x: x[1]["rating"], reverse=True)
    
    for position, (player_id, data) in enumerate(sorted_players, start=1):
        print(f"{position}. {data['name']} — {data['rating']} очков ({data['matches']} матчей)")