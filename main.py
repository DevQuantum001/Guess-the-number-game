import random

# ------------------ CONSTANTS ------------------
BASE_SCORE = 100
HINT_RANGE = 5
VALID_DIFFICULTIES = ["easy", "medium", "hard"]

# ------------------ UTILITY FUNCTIONS ------------------
def is_prime(num: int) -> bool:
    """Return True if num is a prime number, else False."""
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True


def ask_yes_no(prompt: str) -> bool:
    """Ask a yes/no question and return True for yes."""
    return input(prompt).strip().lower() == "yes"


# ------------------ GAME ENGINE ------------------
def play_level(
    name: str,
    min_num: int,
    max_num: int,
    max_attempts: int,
    score_penalty: int
) -> int:
    """
    Run a single game level.
    Returns score (0 if player loses).
    """
    secret = random.randint(min_num, max_num)
    attempts = 0
    won = False

    print(
        f"\n{name.upper()} LEVEL: "
        f"You have {max_attempts} attempts to guess the number "
        f"between {min_num} and {max_num}."
    )

    for i in range(1, max_attempts + 1):
        try:
            guess = int(input(f"Attempt {i}: Enter your guess: "))
            attempts += 1

            if guess == secret:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                won = True
                break
            elif abs(guess - secret) <= 2:
                print("🔥 Very close! Just barely high!" if guess > secret else "🔥 Very close! Just barely low!")
            elif abs(guess - secret) < 10:
                print("Smoking HOT! You're very close.")
            elif guess > secret:
                print("Too high! Try again.")
            else:
                print("Too low! Try again.")

            # Adaptive hints
            if i == max_attempts - 3 and ask_yes_no("Need a hint? (yes/no): "):
                print("Hint: The number is even." if secret % 2 == 0 else "Hint: The number is odd.")
            elif i == max_attempts - 2 and ask_yes_no("Need another hint? (yes/no): "):
                print("Hint: It's a prime number." if is_prime(secret) else "Hint: It's composite.")
            elif i == max_attempts - 1 and ask_yes_no("Last hint? (yes/no): "):
                low = max(min_num, secret - HINT_RANGE)
                high = min(max_num, secret + HINT_RANGE)
                print(f"Hint: The number is between {low} and {high}.")

        except ValueError:
            print("Please enter a valid integer.")

    if not won:
        print(f"GAME OVER! The secret number was {secret}.")
        return 0

    score = max(BASE_SCORE - (attempts * score_penalty), 0)
    return score


# ------------------ LEVEL SELECTOR ------------------
def play(difficulty: str) -> int:
    """Route to the correct difficulty level."""
    if difficulty == "easy":
        return play_level("easy", 1, 20, 7, 5)
    if difficulty == "medium":
        return play_level("medium", 1, 100, 5, 10)
    if difficulty == "hard":
        return play_level("hard", 1, 500, 3, 20)
    return 0


# ------------------ MAIN PROGRAM ------------------
def main() -> None:
    print("🎮 WELCOME TO GUESS THE NUMBER GAME 🎮")

    best_scores = {"easy": None, "medium": None, "hard": None}

    replay = "yes"
    while replay == "yes":
        difficulty = input("Choose difficulty (easy/medium/hard): ").strip().lower()
        while difficulty not in VALID_DIFFICULTIES:
            difficulty = input("Invalid choice. Try again: ").strip().lower()

        score = play(difficulty)

        if best_scores[difficulty] is None or score > best_scores[difficulty]:
            best_scores[difficulty] = score

        replay = input("Do you want to play again? (yes/no): ").strip().lower()

    print("\nThanks for playing! Your best scores:")
    for level, score in best_scores.items():
        if score is not None:
            print(f"{level.capitalize()} level: {score} points")
        else:
            print(f"{level.capitalize()} level: No score recorded")


# ------------------ ENTRY POINT ------------------
if __name__ == "__main__":
    main()
