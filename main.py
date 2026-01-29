from datetime import datetime
from src.game import run_game
from src.storage import load_scores, save_scores
from src.game import get_top_players

def ask_yes_no(message):
    choice = input(message).strip().lower()
    while choice not in ("yes", "no"):
        choice = input("Please enter yes or no: ").strip().lower()
    return choice == "yes"

def main():
    print("🎮 WELCOME TO GUESS THE NUMBER GAME 🎮")

    all_scores = load_scores()

    player = input("Enter your player name: ").strip().lower()
    while not player:
        player = input("Name cannot be empty. Enter again: ").strip().lower()

    for old_player, data in all_scores.items():
        if "stats" not in data:
            all_scores[old_player] = {
                "stats": {
                    "games_played": 0,
                    "last_played": None
                },
                "scores": data
            }
    if player not in all_scores:
        all_scores[player] = {
            "stats": {
                "games_played": 0,
                "last_played": None
            },
            "scores": {
                "easy": 0,
                "medium": 0,
                "hard": 0
            }
        }
    replay = "yes"
    while replay == "yes":
        level, score = run_game()
        all_scores[player]["stats"]["games_played"] += 1
        all_scores[player]["stats"]["last_played"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        prev_best = all_scores[player]["scores"].get(level, 0)
        if score > prev_best:
            all_scores[player]["scores"][level] = score
            print("🏆 New personal best!")

        else:
            print(f"Best remains: {prev_best}")

        save_scores(all_scores)
        replay = input("Play again? (yes/no): ").strip().lower()

    print("\n📊 YOUR BEST SCORES:")
    for lvl, sc in all_scores[player]["scores"].items():
        print(f"{lvl.capitalize()}: {sc}")
    stats = all_scores[player]["stats"]
    print("\n📊 YOUR STATS:")
    print(f"Games Played: {stats['games_played']}")
    print(f"Last Played: {stats['last_played']}")

    if ask_yes_no("\nDo you want to view the leaderboard? (yes/no): "):
        print("\n🏆 GLOBAL LEADERBOARD 🏆")

        for level in ["easy", "medium", "hard"]:
            print(f"\nTop {level.capitalize()} Players:")
            top_players = get_top_players(all_scores, level)

            if not top_players:
                print("  No scores yet.")
                continue

            for rank, (player, score) in enumerate(top_players, start=1):
                print(f"  {rank}. {player} — {score}")


if __name__ == "__main__":
    main()