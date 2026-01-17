import random

def get_feedback(secret, guess):
    correct_pos = sum(s == g for s, g in zip(secret, guess))
    correct_digits = sum(min(secret.count(d), guess.count(d)) for d in set(guess)) - correct_pos
    return correct_pos, correct_digits

def main():
    print("Welcome to Number Mastermind!")
    print("The secret code is a 4-digit number. Try to guess it in 10 attempts.")

    # Generate a 4-digit secret code with unique digits
    digits = list("0123456789")
    random.shuffle(digits)
    secret_code = ''.join(digits[:4])

    attempts = 10
    for i in range(attempts):
        while True:
            guess = input(f"Attempt {i+1}: Enter your 4-digit guess: ")
            if len(guess) == 4 and guess.isdigit():
                break
            print("Please enter exactly 4 digits.")

        correct_pos, correct_digits = get_feedback(secret_code, guess)
        print(f"Correct Position: {correct_pos}, Correct Digit Only: {correct_digits}")

        if correct_pos == 4:
            print("Congratulations! You guessed the correct number!")
            return

    print(f"Out of attempts! The correct number was {secret_code}.")

if __name__ == "__main__":
    main()