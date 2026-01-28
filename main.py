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

    if player not in all_scores:
        all_scores[player] = {}

    replay = "yes"
    while replay == "yes":
        level, score = run_game()

        prev_best = all_scores[player].get(level, 0)
        if score > prev_best:
            all_scores[player][level] = score
            print("🏆 New personal best!")
        else:
            print(f"Best remains: {prev_best}")

        save_scores(all_scores)
        replay = input("Play again? (yes/no): ").strip().lower()

    print("\n📊 YOUR BEST SCORES:")
    for lvl, sc in all_scores[player].items():
        print(f"{lvl.capitalize()}: {sc}")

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