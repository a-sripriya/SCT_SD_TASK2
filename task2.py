import random

def generate_number(min_val=1, max_val=100):
    """
    Generate a random number between min_val and max_val.
    """
    return random.randint(min_val, max_val)

def get_valid_guess():
    """
    Prompt the user until a valid integer is entered.
    """
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            if 1 <= guess <= 100:
                return guess
            else:
                print("Please enter a number between 1 and 100.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

def play_game():
    """
    Main game logic: prompts user to guess the random number.
    """
    print("come on lets play")
    print("Can you guess number it?")
    
    number_to_guess = generate_number()
    attempts = 0

    while True:
        guess = get_valid_guess()
        attempts += 1

        if guess < number_to_guess:
            print("Too low. Try again.")
        elif guess > number_to_guess:
            print(" Too high. Try again.")
        else:
            print(f"Correct! The number was {number_to_guess}.")
            print(f" You guessed it in {attempts} attempt(s)!")
            break

def main():
    """
    Main entry point with replay loop.
    """
    while True:
        play_game()
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing...")
            break

if __name__ == "__main__":
    main()
