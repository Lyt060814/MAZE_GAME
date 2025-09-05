# mini_games/wordle.py

import random  # Import random for selecting a random word
from utilities import clear_screen  # Import clear_screen for updating display

def play_wordle():
    """Main function to play the Wordle game.
    
    The player has to guess a randomly selected 5-letter word within a set number of attempts.
    Correct letters in the correct and incorrect positions are highlighted.
    """
    # Load words from a text file containing possible 5-letter words for the Wordle game.
    with open('words_5.txt', 'r') as file:
        words = [line.strip() for line in file.readlines()]  # Strip whitespace and load words into a list

    while True:  # Main loop to keep playing until the player guesses correctly
        random_word = random.choice(words)  # Randomly select a word from the list
        splitted_random_word = list(random_word)  # Convert the word into a list of characters for comparison
        chances = 0  # Initialize the number of attempts used
        max_chances = 5  # Set maximum allowed attempts
        true_check = False  # Flag to track if the word has been guessed correctly

        print("****** WORDLE ******")  # Display game title

        # Inner game loop, allowing the player to guess up to max_chances
        while chances < max_chances and not true_check:
            # Prompt the player to enter a 5-letter guess
            user_input = input("Guess (Enter a 5 letters word in lowercase): ")
            splitted_input = list(user_input)  # Convert input to a list of characters

            # Check if the input word is exactly 5 letters
            if len(splitted_input) != 5:
                print("Enter a word with only 5 letters")
                continue  # Ask for another guess if input is invalid

            true_check_counter = 0  # Counter to track correctly positioned letters
            # Loop through each letter in the guess and compare it to the target word
            for i in range(len(splitted_input)):
                if splitted_input[i] == splitted_random_word[i]:
                    # Green color for letters in the correct position
                    print(f"\033[92m{splitted_input[i]}\033[0m", end=" ")
                    true_check_counter += 1  # Increase counter for each correct position
                elif splitted_input[i] in splitted_random_word:
                    # Yellow color for letters in the word but in the wrong position
                    print(f"\033[93m{splitted_input[i]}\033[0m", end=" ")
                else:
                    # Display letters not in the word as they are
                    print(splitted_input[i], end=" ")
            print()  # Newline after each attempt

            # Check if the player has guessed all letters correctly
            if true_check_counter == 5:
                true_check = True  # Mark as successful guess
            else:
                chances += 1  # Increase the attempt count if guess was incorrect

        # If the player guessed correctly, congratulate and exit the game
        if true_check:
            print("You guessed it correct!")
            input("Press Enter to return to the maze...")
            break  # Exit the loop and end the game if guessed correctly
        else:
            # If out of attempts, reveal the correct word and restart the game
            print(f"You couldn't guess the word! It was {random_word}")
            input("Press Enter to try again...")
            clear_screen()  # Clear the screen before restarting

