import random
from src.utils import is_prime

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
                print("Too high!")
            else:
                print("Too low!")

            if i == max_attempts - 3:
                print("Hint:", "Even" if secret % 2 == 0 else "Odd")
            elif i == max_attempts - 2:
                print("Hint:", "Prime" if is_prime(secret) else "Composite")
        except ValueError:
            print("Enter a valid number.")

    else:
        print("GAME OVER! Number was:", secret)

    return max(100 - attempts * score_penalty, 0)
