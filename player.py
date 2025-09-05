# player.py

from mini_games.tic_tac_toe import play_tic_tac_toe  # Import Tic Tac Toe game function
from mini_games.hangman import play_hangman  # Import Hangman game function
from mini_games.wordle import play_wordle  # Import Wordle game function
from mini_games.trivia import play_trivia  # Import Trivia game function
from mini_games.math_puzzle import play_math_puzzle  # Import Math Puzzle game function
from mini_games.number_guessing import play_number_guessing  # Import Number Guessing game function
from mini_games.riddle import play_riddle_game  # Import Riddle game function
from mini_games._2048 import play_2048  # Import 2048 game function

from utilities import clear_screen, get_key, load_logo  # Import utility functions for screen clearing, key input, and logo loading
import os
import sys

# Symbols used in the maze
WALL = "▀▁▂▃▄▅▆▇█▉▊▋▌▍▎▏▐▔▕❘❙❚"
SPECIAL_ITEM_2048 = "░"
SPECIAL_ITEM_TICTACTOE = "▒"
SPECIAL_ITEM_WORDLE = "▓"
SPECIAL_ITEM_TRIVIA = "¤"
SPECIAL_ITEM_MATH_PUZZLE = "♦"
SPECIAL_ITEM_HANGMAN = "¶" 
SPECIAL_ITEM_NUMBER_GUESSING = "?"
SPECIAL_ITEM_RIDDLE = "@"

PATH = " "  # Symbol for navigable path in the maze
EXIT = "E"  # Symbol representing the exit of the maze
PLAYER = "P"  # Symbol representing the player
logo = load_logo()  # Load the ASCII logo from logo.txt

# Directions mapping for player movement
DIRECTIONS = {
    "w": (-1, 0),  # Up
    "s": (1, 0),   # Down
    "a": (0, -1),  # Left
    "d": (0, 1)    # Right
}

def play_maze(maze):
    """Main function to handle maze navigation and gameplay.

    Args:
        maze (list): A 2D list representing the maze structure.
    """
    player_pos = (1, 1)  # Starting position of the player in the maze
    exit_pos = locate_exit(maze)  # Find the exit position in the maze

    while True:
        clear_screen()  # Clear the terminal screen
        from maze import display_maze  # Import display_maze function from maze module
        display_maze(maze, player_pos)  # Display the maze with player's current position
        
        # Check if player reached the exit
        if player_pos == exit_pos:
            print("!!Congratulations! You reached the exit!!")
            print("!!NEW LEVEL AVAILABLE!!")
            input("Press ENTER to return to the main menu! Thanks for playing!")
            break  # Exit the loop and end the game

        move = get_key().lower()  # Get player input for movement or actions
        
        # Check for pause key
        if move == 'p':
            pause_menu()  # Call the pause menu function when 'p' is pressed
            continue  # Resume game after pause

        # Handle movement based on DIRECTIONS dictionary
        if move in DIRECTIONS:
            dy, dx = DIRECTIONS[move]  # Determine movement direction
            new_y, new_x = player_pos[0] + dy, player_pos[1] + dx  # Calculate new position

            # Check if the new position is within bounds and not a wall
            if (0 <= new_x < len(maze[0]) and 0 <= new_y < len(maze) and 
                maze[new_y][new_x] not in WALL):

                # Handle special items (mini-games) and update player position
                player_pos = handle_special_items(maze, new_y, new_x)
                if player_pos is None:
                    return  # Exit the game loop if a mini-game requires it


def locate_exit(maze):
    """Finds the exit position in the maze.

    Args:
        maze (list): A 2D list representing the maze structure.

    Returns:
        tuple: Coordinates of the exit as (y, x).
    """
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == EXIT:
                return (y, x)  # Return the coordinates of the exit
    return None  # Return None if no exit is found


def handle_special_items(maze, new_y, new_x):
    """Handles encounters with special items (mini-games) in the maze.

    Args:
        maze (list): A 2D list representing the maze structure.
        new_y (int): New Y-coordinate for the player.
        new_x (int): New X-coordinate for the player.

    Returns:
        tuple: The player's new position if mini-game is completed, or None if game loop exits.
    """
    cell = maze[new_y][new_x]  # Get the character of the cell at the new position
    
    # Check the type of special item and start corresponding mini-game
    if cell == SPECIAL_ITEM_2048:
        print("You found a special door! To proceed, you need to create a '64' in a game of 2048.")
        input("Press Enter to start the game of 2048...")
        play_2048()
        maze[new_y][new_x] = PATH  # Clear the item after playing
    elif cell == SPECIAL_ITEM_TICTACTOE:
        print("You found a special door! To proceed, you need to tie in a game of Tic Tac Toe.")
        input("Press Enter to start the game of Tic Tac Toe...")
        play_tic_tac_toe()
        maze[new_y][new_x] = PATH  # Clear the item after playing
    elif cell == SPECIAL_ITEM_WORDLE:
        print("You found a special door! To proceed, you need to complete a game of Wordle.")
        input("Press Enter to start the game of Wordle...")
        play_wordle()
        maze[new_y][new_x] = PATH  # Clear the item after playing
    elif cell == SPECIAL_ITEM_TRIVIA:
        print("You found a special door! To proceed, you need to answer a trivia question correctly.")
        input("Press Enter to start the trivia game...")
        play_trivia()
        maze[new_y][new_x] = PATH  # Clear the item after playing
    elif cell == SPECIAL_ITEM_MATH_PUZZLE:
        print("You found a special door! To proceed, you need to solve a math puzzle.")
        input("Press Enter to start the math puzzle...")
        play_math_puzzle()
        maze[new_y][new_x] = PATH  # Clear the item after playing
    elif cell == SPECIAL_ITEM_HANGMAN:
        print("You found a special door! To proceed, you need to win a game of Hangman.")
        input("Press Enter to start the Hangman game...")
        play_hangman()
        maze[new_y][new_x] = PATH  # Clear the item after playing
    elif cell == SPECIAL_ITEM_NUMBER_GUESSING:
        print("You found a special door! To proceed, you need to win the Number Guessing Game.")
        input("Press Enter to start the Number Guessing Game...")
        play_number_guessing()
        maze[new_y][new_x] = PATH  # Clear the item after playing
    elif cell == SPECIAL_ITEM_RIDDLE:
        print("You found a special item! To proceed, you need to solve a riddle.")
        input("Press Enter to start the riddle game...")
        play_riddle_game()
        maze[new_y][new_x] = PATH  # Clear the item after playing

    return (new_y, new_x)  # Return the updated player position


def pause_menu():
    """Displays the pause menu with options to continue or quit the game."""
    while True:
        clear_screen()  # Clear the screen for a clean pause menu display
        terminal_width = os.get_terminal_size().columns  # Get terminal width for centered display
        
        # Display ASCII logo in pause menu
        for line in logo.splitlines():
            print(line.center(terminal_width))
        print("Game paused.")
        
        options = ["Continue Game", "Quit Game"]  # Options in the pause menu
        selected_index = 0  # Track the selected menu option

        while True:
            clear_screen()  # Refresh pause menu screen for updated display
            for line in logo.splitlines():
                print(line.center(terminal_width))
            # Display options, highlighting the selected option
            for i, option in enumerate(options):
                if i == selected_index:
                    print(f"✿ ❀ ✿ {option} ✿ ❀ ✿".center(terminal_width))
                else:
                    print(option.center(terminal_width))
            
            key = get_key().lower()  # Get input for menu navigation
            if key == "w" and selected_index > 0:
                selected_index -= 1  # Move selection up
            elif key == "s" and selected_index < len(options) - 1:
                selected_index += 1  # Move selection down
            elif key == "\r" or key == "\n":
                if selected_index == 0:
                    return  # Continue game if "Continue" is selected
                elif selected_index == 1:
                    sys.exit()  # Quit game if "Quit" is selected


