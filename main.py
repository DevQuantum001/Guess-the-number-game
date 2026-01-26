import random

def is_prime(num):
    """Check if a number is prime."""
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
# Example usage:
# result = is_prime(17)
# print(f"17 is prime: {result}")  # Output: True

print("🎮 WELCOME TO GUESS THE NUMBER GAME 🎮")
print("You have 5 attempts to guess the secret number between 1 and 100.")

secret = random.randint(1, 100)
attempts = 0

for i in range(5):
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

        # Give hints on certain attempts
        if i == 2:
            option = input("Need a hint? (yes/no): ").strip().lower()
            if option == "yes":
                print("Hint: The number is even." if secret % 2 == 0 else "Hint: The number is odd.")
        elif i == 3:
            option = input("Need another hint? (yes/no): ").strip().lower()
            if option == "yes":
                print("Hint: It's a prime number." if is_prime(secret) else "Hint: It's composite.")
        elif i == 4:
            option = input("Last hint? (yes/no): ").strip().lower()
            if option == "yes":
                print(f"Hint: The number is between {max(1, secret-5)} and {min(100, secret+5)}.")
    except ValueError:
        print("Please enter a valid number.")

else:
    print("GAME OVER! The secret number was:", secret)
