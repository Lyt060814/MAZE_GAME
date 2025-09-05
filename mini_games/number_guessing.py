# mini_games/number_guessing.py

import random  # Import random for generating a random number
from utilities import clear_screen  # Import clear_screen for updating display

def play_number_guessing():
    """Main function to play the Number Guessing game.
    
    The player has to guess a randomly selected number within a range, 
    with feedback provided to narrow down the guessing range.
    """
    number_to_guess = random.randint(1, 100)  # Randomly select a number between 1 and 100
    attempts = 7  # Allow the player 7 attempts to guess the number
    low, high = 1, 100  # Initialize the range for feedback to the player

    while attempts > 0:
        clear_screen()  # Clear the screen each round to update the display
        print("Welcome to the Number Guessing Game!")
        print("You need to guess the number between 1 and 100.")
        print(f"Current range: {low} - {high}")  # Display the current narrowed range
        print(f"Attempt {8 - attempts}/7")  # Display the attempt number out of 7

        try:
            # Prompt player for their guess and convert it to an integer
            guess = int(input("Enter your guess: "))
            
            # Check if the guessed number matches the target number
            if guess == number_to_guess:
                clear_screen()
                print(f"Congratulations! You've guessed the number correctly! It was {number_to_guess}.")
                input("Press Enter to return to the maze...")
                return  # End the game if guessed correctly
            elif guess < number_to_guess:
                # Update the lower bound of the range if the guess is too low
                low = max(low, guess + 1)
            else:
                # Update the upper bound of the range if the guess is too high
                high = min(high, guess - 1)
            
            attempts -= 1  # Decrement attempts after each guess

        except ValueError:
            print("Please enter a valid number.")  # Handle non-integer input gracefully

    # If player fails to guess within the attempts, display the correct number and restart
    clear_screen()
    print(f"Out of attempts! The correct number was {number_to_guess}.")
    input("Press Enter to try again...")
    play_number_guessing()  # Restart the game if they fail

