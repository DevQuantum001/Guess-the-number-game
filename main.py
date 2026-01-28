from src.game import run_game

def main():
    print("🎮 WELCOME TO GUESS THE NUMBER GAME 🎮")
    bestscore = {}

    replay = "yes"
    while replay == "yes":
        run_game(bestscore)
        replay = input("Play again? (yes/no): ").strip().lower()

    print("\nBest Scores:")
    for level, score in bestscore.items():
        print(f"{level.capitalize()}: {score}")

if __name__ == "__main__":
    main()
