from src.game import run_game
from src.storage import load_scores, save_scores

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

if __name__ == "__main__":
    main()

