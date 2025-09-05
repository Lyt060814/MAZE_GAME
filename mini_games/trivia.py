# mini_games/trivia.py

import random  # Import random for selecting a random question
from utilities import clear_screen  # Import clear_screen for updating display

def play_trivia():
    """Main function to play the Trivia game.
    
    The player must answer a randomly selected trivia question within a limited number of attempts.
    """
    # List of trivia questions and their answers
    questions = [
        {"question": "What is the capital of France?", "answer": "Paris"},
        {"question": "What is the largest planet in our solar system?", "answer": "Jupiter"},
        {"question": "How many continents are there on Earth?", "answer": "7"}
    ]
    question = random.choice(questions)  # Randomly select one question from the list
    attempts = 3  # Set the number of attempts allowed for the player

    # Game loop to allow multiple attempts
    while attempts > 0:
        # Prompt the player with the question and display remaining attempts
        user_answer = input(f"{question['question']} (Attempts left: {attempts}): ")
        
        # Check if the player's answer matches the correct answer, ignoring case
        if user_answer.strip().lower() == question['answer'].lower():
            input("Correct! Press Enter to return to the maze...")  # Congratulate on correct answer
            return  # Exit the function if the answer is correct
        else:
            print("Incorrect. Try again.")  # Prompt if the answer is incorrect
            attempts -= 1  # Decrease the number of attempts remaining
    
    # If the player runs out of attempts, display the correct answer
    print(f"Out of attempts! The correct answer was: {question['answer']}")
    input("Press Enter to try again...")  # Prompt before restarting
    play_trivia()  # Restart the trivia game if the player fails

