import random

def is_prime(num):
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num**0.5) + 1, 2):
        if num % i == 0:
            return False
    return True

def play_level(name, min_num, max_num, max_attempts, score_penalty):
    secret = random.randint(min_num, max_num)
    attempts = 0
    print(f"{name.upper()} LEVEL: You have {max_attempts} attempts to guess the number between {min_num} and {max_num}.")
    for i in range(max_attempts):
        try:
            guess = int(input(f"Attempt {i+1}: Enter your guess: "))
            attempts += 1

            if guess == secret:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                break
            elif abs(guess - secret) <= 2:
                print("🔥 You're on fire! Just barely high!" if guess > secret else "🔥 You're on fire! Just barely low!")
            elif abs(guess - secret) < 10:
                print("Smoking HOT! You're very close.")
            elif guess > secret:
                print("Too high! Try again.")
            else:
                print("Too low! Try again.")

            if i == max(max_attempts - 4, 0):
                option = input("Need a hint? (yes/no): ").strip().lower()
                if option == "yes":
                    print("Hint: The number is even." if secret % 2 == 0 else "Hint: The number is odd.")
            elif i == max(max_attempts - 3, 0):
                option = input("Need another hint? (yes/no): ").strip().lower()
                if option == "yes":
                    print("Hint: It's a prime number." if is_prime(secret) else "Hint: It's composite.")
            elif i == max(max_attempts - 2, 0):
                option = input("Last hint? (yes/no): ").strip().lower()
                if option == "yes":
                    print(f"Hint: The number is between {max(min_num, secret-5)} and {min(max_num, secret+5)}.")
        except ValueError:
            print("Please enter a valid number.")

    else:
        print("GAME OVER! The secret number was:", secret)
    return max(100 - (attempts * score_penalty), 0)

def play():
    if difficulty == "easy":
        return play_level("easy", 1, 20, 7, 5)
    elif difficulty == "medium":
        return play_level("medium", 1, 100, 5, 10)
    elif difficulty == "hard":
        return play_level("hard", 1, 500, 3, 20)

print("🎮 WELCOME TO GUESS THE NUMBER GAME 🎮")

bestscore = {"easy": None, "medium": None, "hard": None}
replay = "yes"
while replay == "yes":
    difficulty = input("Choose difficulty (easy/medium/hard): ").strip().lower()
    while difficulty not in ["easy", "medium", "hard"]:
        difficulty = input("Invalid choice. Try again: ").strip().lower()
    score = play()
    if bestscore[difficulty] is None:
        bestscore[difficulty] = score
    else:
        bestscore[difficulty] = max(bestscore[difficulty], score)
    replay=input("Do you want to play again? (yes/no): ").strip().lower()
print("Thanks for playing! Your best scores were:")
for level, score in bestscore.items():
    if score is not None:
        print(f"{level.capitalize()} level: {score} points")
    else:
        print(f"{level.capitalize()} level: No score recorded")