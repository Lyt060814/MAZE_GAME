# mini_games/2048.py

import random  # Import random for tile placement and random choices
from utilities import clear_screen, get_key  # Import utilities for clearing screen and getting input

def init_board():
    """Initializes the 2048 game board as a 4x4 grid filled with zeros.

    Returns:
        list: A 2D list representing the initial empty board.
    """
    return [[0] * 4 for _ in range(4)]  # Create a 4x4 grid with all values set to 0

def add_new_tile(board):
    """Adds a new tile (2 or 4) to a random empty spot on the board.

    Args:
        board (list): The current game board.
    """
    empty_tiles = [(r, c) for r in range(4) for c in range(4) if board[r][c] == 0]  # Find all empty tiles
    if empty_tiles:
        r, c = random.choice(empty_tiles)  # Randomly choose an empty tile
        board[r][c] = 4 if random.random() > 0.9 else 2  # Place a 4 with a 10% chance, otherwise a 2

def slide(row):
    """Slides all non-zero elements in a row to the left, filling the remaining spaces with zeros.

    Args:
        row (list): A row from the game board.

    Returns:
        list: The row after sliding all elements to the left.
    """
    new_row = [i for i in row if i != 0]  # Filter out all zeros
    while len(new_row) < 4:
        new_row.append(0)  # Append zeros to make the row length 4
    return new_row

def combine(row):
    """Combines adjacent tiles with the same value in a row by doubling the first and setting the second to zero.

    Args:
        row (list): A row from the game board.

    Returns:
        list: The row after combining tiles.
    """
    for i in range(3):
        if row[i] == row[i + 1] and row[i] != 0:  # Check if adjacent tiles are the same and non-zero
            row[i] *= 2  # Double the value of the first tile
            row[i + 1] = 0  # Set the second tile to zero
    return row

def move_left(board):
    """Performs a left move on the board, sliding and combining all rows.

    Args:
        board (list): The current game board.

    Returns:
        list: The updated board after moving left.
    """
    new_board = []
    for row in board:
        new_board.append(slide(combine(slide(row))))  # Slide, combine, then slide again
    return new_board

def rotate_board(board):
    """Rotates the board 90 degrees clockwise.

    Args:
        board (list): The current game board.

    Returns:
        list: The board after a 90-degree rotation.
    """
    return [list(row) for row in zip(*board[::-1])]  # Transpose and reverse rows to rotate

def check_64_created(board):
    """Checks if there is a tile with the value 64 on the board.

    Args:
        board (list): The current game board.

    Returns:
        bool: True if a 64 tile is found, False otherwise.
    """
    for row in board:
        if 64 in row:  # Look for a 64 tile in each row
            return True
    return False

def play_2048():
    """Main function to play the 2048 game. Handles game logic, input, and display."""
    board = init_board()  # Initialize an empty game board
    add_new_tile(board)  # Add two initial tiles
    add_new_tile(board)
    
    while True:
        clear_screen()  # Clear the screen for fresh display
        for row in board:
            print("    ".join([str(num).rjust(4) if num != 0 else "    " for num in row]))  # Display the board

        print("Use WASD keys to move. Press 'p' to pause the game.")

        move = get_key().lower()  # Get player input for movement or pause

        if move == 'p':
            input("Game paused. Press Enter to continue.")  # Pause the game until Enter is pressed

        elif move in 'wasd':
            # Rotate board and move left based on input direction
            if move == 'w':  # Up move
                board = rotate_board(board)
                board = rotate_board(board)
                board = rotate_board(board)
                board = move_left(board)
                board = rotate_board(board)
            elif move == 's':  # Down move
                board = rotate_board(board)
                board = move_left(board)
                board = rotate_board(board)
                board = rotate_board(board)
                board = rotate_board(board)
            elif move == 'a':  # Left move
                board = move_left(board)
            elif move == 'd':  # Right move
                board = rotate_board(board)
                board = rotate_board(board)
                board = move_left(board)
                board = rotate_board(board)
                board = rotate_board(board)

            add_new_tile(board)  # Add a new tile after each move

            # Check if the player has created a '64' tile to win
            if check_64_created(board):
                clear_screen()
                for row in board:
                    print("    ".join([str(num).rjust(4) if num != 0 else "    " for num in row]))
                print("Congratulations! You have successfully created a '64'.")
                input("Press Enter to return to the maze...")
                return  # Exit the game on success

            # Check if there are no empty tiles left to determine game over
            elif all(board[r][c] != 0 for r in range(4) for c in range(4)):
                print("Game over! You did not create a '64'. You must try again.")
                input("Press Enter to restart the 2048 game...")
                board = init_board()  # Reset the board for a new game
                add_new_tile(board)
                add_new_tile(board)

