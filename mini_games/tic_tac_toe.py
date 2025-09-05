# mini_games/tic_tac_toe.py

from random import choice  # Import choice for selecting random moves
from utilities import clear_screen, get_key  # Import utilities for screen clearing and input handling
from time import sleep  # Import sleep to pause between invalid move messages

# Initialize an empty board for Tic Tac Toe
empty_board = [" " for _ in range(9)]  # 9 empty spaces representing a 3x3 grid

class Player:
    """Class to represent a Tic Tac Toe player, either human or computer."""
    def __init__(self, name, is_computer=False):
        self.name = name  # Name of the player
        self.letter = "None"  # Placeholder for the player's letter (X or O)
        self.is_computer = is_computer  # Boolean to indicate if the player is a computer

def play_tic_tac_toe():
    """Main function to play Tic Tac Toe game."""
    board = list(empty_board)  # Create a fresh copy of the empty board
    p1 = Player("P1")  # Initialize player one
    p2 = Player("Computer", is_computer=True)  # Initialize player two as computer

    letters = ["X", "O"]
    p1.letter = choice(letters)  # Randomly assign X or O to player one
    letters.remove(p1.letter)  # Assign the remaining letter to the computer
    p2.letter = letters[0]

    active_player = p1  # Set the first player as the active player

    # Game loop
    while True:
        clear_screen()  # Clear the screen to update the board display
        print("Tic Tac Toe")  # Display the game title
        # Display the board with positions
        print(" " * 10 + f" {board[6]} | {board[7]} | {board[8]} ")
        print(" " * 10 + "---+---+---")
        print(" " * 10 + f" {board[3]} | {board[4]} | {board[5]} ")
        print(" " * 10 + "---+---+---")
        print(" " * 10 + f" {board[0]} | {board[1]} | {board[2]} ")
        print(f"PlayerOne: {p1.letter}         PlayerTwo: {p2.letter}")

        # Get the move from the active player
        if active_player.is_computer:
            move = computer_move(board)  # Generate a move for the computer
        else:
            move = make_move(active_player, board)  # Get a valid move from the human player

        board[move - 1] = active_player.letter  # Update the board with the player's move

        # Check for a win or draw
        if check_win(active_player, board) or " " not in board:  # Win or draw conditions
            clear_screen()
            print("Tic Tac Toe - Final Board")
            print(" " * 10 + f" {board[6]} | {board[7]} | {board[8]} ")
            print(" " * 10 + "---+---+---")
            print(" " * 10 + f" {board[3]} | {board[4]} | {board[5]} ")
            print(" " * 10 + "---+---+---")
            print(" " * 10 + f" {board[0]} | {board[1]} | {board[2]} ")
            break  # End the game if a player wins or all spaces are filled (draw)

        # Switch the active player for the next turn
        active_player = p2 if active_player == p1 else p1

    input("Congratulations! Press Enter to return to the maze...")  # Prompt to exit back to the maze

def computer_move(board):
    """Generates a random move for the computer.

    Args:
        board (list): The current Tic Tac Toe board.

    Returns:
        int: The board position selected for the move.
    """
    available_moves = [i + 1 for i in range(9) if board[i] == " "]  # List of empty positions
    return choice(available_moves)  # Choose a random available move

def make_move(player, board):
    """Prompts the player to make a move and validates the input.

    Args:
        player (Player): The player making the move.
        board (list): The current Tic Tac Toe board.

    Returns:
        int: The valid move position chosen by the player.
    """
    previous_moves = set()  # Track moves to prevent duplicates
    while True:
        print("Example Grid:")
        print(" " * 10 + " 7 | 8 | 9 ")
        print(" " * 10 + "---+---+---")
        print(" " * 10 + " 4 | 5 | 6 ")
        print(" " * 10 + "---+---+---")
        print(" " * 10 + " 1 | 2 | 3 ")
        move = input(f"{player.name} Move (1-9): ")  # Prompt player for input
        try:
            move = int(move)
            # Check if the move is valid
            if move in previous_moves:
                print("Illegal Move, you cannot input the same number more than once.")
                sleep(1.5)  # Brief pause to display error message
                continue
            if move < 1 or move > 9 or board[move - 1] != " ":
                print("Illegal Move, try again.")
                sleep(1.5)
                continue
            previous_moves.add(move)  # Add move to history and return the valid move
            return move
        except ValueError:
            print("Invalid input, please enter a number between 1 and 9.")
            sleep(1.5)  # Pause to display error message

def check_win(player, board):
    """Checks if the player has won the game.

    Args:
        player (Player): The player to check for a win.
        board (list): The current Tic Tac Toe board.

    Returns:
        bool: True if the player has won, False otherwise.
    """
    letter = player.letter  # Get the player's letter (X or O)
    # Win conditions represented by index positions on the board
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    # Check each win condition to see if the player's letter occupies all three spots
    for condition in win_conditions:
        if all(board[i] == letter for i in condition):
            return True  # Player has won if any condition is met
    return False  # Return False if no win conditions are met

