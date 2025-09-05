# mini_games/riddle.py

import random  # Import random for selecting a random riddle
from utilities import clear_screen  # Import clear_screen for updating display

def play_riddle_game():
    """Main function to play the Riddle Game.
    
    The player has to solve a randomly selected riddle within a limited number of attempts.
    """
    # List of riddles with answers
    riddles = [
        {"riddle": "What has to be broken before you can use it?", "answer": "egg"},
        {"riddle": "I’m tall when I’m young, and I’m short when I’m old. What am I?", "answer": "candle"},
        {"riddle": "What month of the year has 28 days?", "answer": "all"}
    ]

    while True:
        selected_riddle = random.choice(riddles)  # Select a random riddle from the list
        attempts = 3  # Set the maximum number of attempts for the riddle
        feedback = ""  # Variable to store feedback for the player after each guess

        while attempts > 0:
            clear_screen()  # Clear the screen to update the display

            # Display the riddle and the current number of attempts remaining
            print(f"Riddle: {selected_riddle['riddle']}")
            print(f"You have {attempts} attempts remaining.\n")

            # Display feedback below the question if there was an incorrect answer
            if feedback:
                print(feedback + "\n")

            # Prompt the player for their answer and convert it to lowercase for consistency
            answer = input("Your answer: ").lower()

            # Check if the player's answer is correct
            if answer == selected_riddle["answer"]:
                clear_screen()  # Clear the screen to show the success message
                print("Correct! You solved the riddle.")
                input("Press Enter to return to the maze...")
                return  # Exit the function when the riddle is solved
            else:
                attempts -= 1  # Reduce the number of attempts left
                feedback = "Incorrect answer."  # Update feedback to indicate an incorrect answer

        # If the player runs out of attempts, prompt to try a new riddle
        clear_screen()
        print("Out of attempts! Try another riddle.")
        input("Press Enter to try again...")

