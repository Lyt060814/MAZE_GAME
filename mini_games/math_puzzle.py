# mini_games/math_puzzle.py

import random  # Import random for generating random numbers
from utilities import clear_screen  # Import clear_screen for updating display

def play_math_puzzle():
    """Main function to play the Math Puzzle game. Player must solve 3 math puzzles to proceed."""
    clear_screen()
    print("Solve 3 different math puzzles to proceed.")

    def generate_complex_arithmetic():
        """Generates a complex arithmetic question involving two operations.

        Returns:
            tuple: A string containing the question and an integer with the answer.
        """
        num1 = random.randint(10, 50)  # First random number between 10 and 50
        num2 = random.randint(10, 50)  # Second random number between 10 and 50
        num3 = random.randint(1, 20)  # Third random number between 1 and 20
        operations = ["+", "-"]  # Allowed operations
        op1, op2 = random.sample(operations, 2)  # Randomly select two operations

        # Apply the first operation
        if op1 == "+":
            part1 = num1 + num2
        elif op1 == "-":
            part1 = num1 - num2

        # Apply the second operation and form the question
        if op2 == "+":
            answer = part1 + num3
            question = f"({num1} {op1} {num2}) {op2} {num3}"
        elif op2 == "-":
            answer = part1 - num3
            question = f"({num1} {op1} {num2}) {op2} {num3}"
        
        return question, answer

    def generate_arithmetic_sequence():
        """Generates an arithmetic sequence question, asking for the next term.

        Returns:
            tuple: A string containing the sequence question and an integer with the answer.
        """
        start = random.randint(1, 10)  # Start of the sequence
        diff = random.randint(2, 5)  # Common difference in the sequence
        terms = [start + i * diff for i in range(5)]  # Generate the first 5 terms
        answer = terms[-1] + diff  # Calculate the next term in the sequence
        question = f"Find the next number in the sequence: {', '.join(map(str, terms))}, ..."
        return question, answer

    def generate_simple_algebra():
        """Generates a simple algebra problem of the form ax + b = c.

        Returns:
            tuple: A string containing the algebra question and an integer with the answer.
        """
        a = random.randint(1, 10)  # Coefficient of x
        x = random.randint(1, 10)  # Solution for x
        b = random.randint(1, 10)  # Constant term
        c = a * x + b  # Calculate the result for ax + b = c
        question = f"Solve for x: {a}x + {b} = {c}"
        answer = x  # Return the original value of x as the answer
        return question, answer

    def generate_percentage_problem():
        """Generates a percentage problem.

        Returns:
            tuple: A string containing the percentage question and an integer with the answer.
        """
        total = random.choice([10, 20, 30, 50])  # Total amount
        percent = random.choice([10, 20, 30, 50])  # Select a percentage from common values
        answer = (total * percent) / 100  # Calculate the percentage of the total
        question = f"What is {percent}% of {total}?"
        return question, answer

    # List of question-generating functions
    question_generators = [
        generate_complex_arithmetic,
        generate_arithmetic_sequence,
        generate_simple_algebra,
        generate_percentage_problem,
    ]

    # Player must solve 3 different questions to proceed
    questions_to_solve = 3
    for i in range(questions_to_solve):
        # Randomly choose a question type and generate a question-answer pair
        question, answer = random.choice(question_generators)()
        attempts = 3  # Allow the player 3 attempts per question

        while attempts > 0:
            try:
                # Prompt the player for an answer to the question
                user_answer = int(input(f"Puzzle {i + 1}: {question} = "))
                if user_answer == answer:
                    print("Correct!")
                    break  # Exit the loop if the answer is correct
                else:
                    attempts -= 1
                    print(f"Incorrect. You have {attempts} attempts left.")  # Indicate remaining attempts
            except ValueError:
                print("Please enter a valid number.")  # Handle non-integer input
                attempts -= 1  # Count non-integer input as a failed attempt

        # If the player fails to answer correctly after all attempts, restart the puzzle
        if attempts == 0:
            print("You ran out of attempts on one of the puzzles.")
            input("Press Enter to retry the entire math puzzle...")
            return play_math_puzzle()  # Restart all puzzles if any question is failed

    # If all questions are answered correctly, allow the player to proceed
    input("Congratulations! You solved all puzzles. Press Enter to return to the maze...")

