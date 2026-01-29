from src.levels import play_level

def run_game():
    difficulty = input("Choose difficulty (easy/medium/hard): ").strip().lower()
    while difficulty not in ["easy", "medium", "hard"]:
        difficulty = input("Invalid choice. Try again: ").strip().lower()

    if difficulty == "easy":
        score = play_level("easy", 1, 20, 7, 5)
    elif difficulty == "medium":
        score = play_level("medium", 1, 100, 5, 10)
    else:
        score = play_level("hard", 1, 500, 3, 20)

    return difficulty, score

def get_top_players(all_scores, difficulty, limit=5):
    leaderboard = []

    for player, data in all_scores.items():
        score = data["scores"].get(difficulty)
        if score is not None:
            leaderboard.append((player, score))

    leaderboard.sort(key=lambda x: x[1], reverse=True)
    return leaderboard[:limit]
