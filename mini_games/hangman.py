# mini_games/hangman.py

import random  # Import random for selecting a random word
from utilities import clear_screen  # Import clear_screen for updating the display

# ASCII art for each stage of the hangman game
HANGMAN_PICS = ['''
   +---+
       |
       |
       |
      ===''', '''
   +---+
   O   |
       |
       |
      ===''', '''
   +---+
   O   |
   |   |
       |
      ===''', '''
   +---+
   O   |
  /|   |
       |
      ===''', '''
   +---+
   O   |
  /|\  |
       |
      ===''', '''
   +---+
   O   |
  /|\  |
  /    |
      ===''', '''
   +---+
   O   |
  /|\  |
  / \  |
      ===''']

# Load words from words_10.txt file for the Hangman game
with open('words_10.txt', 'r') as file:
    words = [line.strip() for line in file.readlines()]  # Read each line, strip whitespace, and create a list of words

def get_random_word(word_list):
    """Selects a random word from the given list of words.

    Args:
        word_list (list): List of words to choose from.

    Returns:
        str: A randomly selected word from the list.
    """
    return random.choice(word_list)  # Return a random word from the list

def display_board(missed_letters, correct_letters, secret_word):
    """Displays the current game board with missed and correctly guessed letters.

    Args:
        missed_letters (str): String of letters that were guessed incorrectly.
        correct_letters (str): String of letters that were guessed correctly.
        secret_word (str): The word that the player is trying to guess.
    """
    print(HANGMAN_PICS[len(missed_letters)])  # Display the hangman image based on missed letters count
    print()
    print(f"Missed letters: {' '.join(missed_letters)}")  # Show all missed letters
    blanks = ['_' if letter not in correct_letters else letter for letter in secret_word]  # Display blanks for unguessed letters
    print(" ".join(blanks))  # Display the current state of the word with correct guesses
    print()  # Add a blank line for spacing

def get_guess(already_guessed):
    """Prompts the player to guess a letter and validates the input.

    Args:
        already_guessed (str): String of letters already guessed by the player.

    Returns:
        str: The player's guessed letter if valid.
    """
    while True:
        guess = input("Guess a letter: ").lower()  # Prompt for a letter and convert to lowercase
        if len(guess) != 1:
            print("Please enter a single letter.")  # Ensure the input is only one character
        elif guess in already_guessed:
            print("You have already guessed that letter. Choose again.")  # Avoid duplicate guesses
        elif guess not in 'abcdefghijklmnopqrstuvwxyz':
            print("Please enter a LETTER.")  # Ensure the input is a valid letter
        else:
            return guess  # Return the valid guess

def play_hangman():
    """Main function to play the Hangman game."""
    print("H A N G M A N")  # Game title
    missed_letters = ""  # Track incorrect guesses
    correct_letters = ""  # Track correct guesses
    secret_word = get_random_word(words)  # Select a random word from the word list
    game_is_done = False  # Track if the game is completed

    while True:
        clear_screen()  # Clear the screen each time to update in place
        display_board(missed_letters, correct_letters, secret_word)  # Display the current game board
        
        guess = get_guess(missed_letters + correct_letters)  # Get a valid letter guess from the player

        if guess in secret_word:
            correct_letters += guess  # Add to correct letters if the guess is in the word

            # Check if the player has guessed all letters in the word
            if all(letter in correct_letters for letter in secret_word):
                clear_screen()  # Clear the screen to show the final state
                display_board(missed_letters, correct_letters, secret_word)
                print(f'Yes! The secret word is "{secret_word}"! You have won!')  # Winning message
                game_is_done = True  # Mark the game as completed
        else:
            missed_letters += guess  # Add to missed letters if the guess is incorrect

            # Check if the player has run out of guesses
            if len(missed_letters) == len(HANGMAN_PICS) - 1:
                clear_screen()  # Clear the screen to show the final state
                display_board(missed_letters, correct_letters, secret_word)
                print(f'You have run out of guesses! The word was "{secret_word}".')  # Losing message
                input("Press Enter to try again...")
                return play_hangman()  # Restart the Hangman game if the player loses

        # Exit the game if completed
        if game_is_done:
            input("Congratulations! Press Enter to return to the maze...")
            break  # End the game and return to the main maze

