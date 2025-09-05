# main.py

from maze import load_maze, display_maze  # Import functions for loading and displaying the maze
from player import play_maze  # Import the main game loop function for maze gameplay
from utilities import clear_screen, get_key, load_logo  # Import utility functions for screen clearing, key input, and logo loading
import os  # Import os module for accessing terminal width

def main_menu():
    logo = load_logo()  # Load the ASCII art logo from logo.txt
    selected_index = 0  # Track the selected menu option
    options = ["Play Game", "Quit"]  # Main menu options
    level_options = ["LEVEL 1 (10x10)", "LEVEL 2 (15x15)", "LEVEL 3 (20x20)", "LEVEL 4 (25x25)"]  # Level selection options

    # Main menu loop
    while True:
        clear_screen()  # Clear the terminal screen for a clean display
        terminal_width = os.get_terminal_size().columns  # Get the width of the terminal for centered display
        
        # Display the ASCII art logo centered
        for line in logo.splitlines():
            print(line.center(terminal_width))

        # Display menu options, highlighting the selected one
        for i, option in enumerate(options):
            if i == selected_index:
                # Highlight selected option with decorative symbols
                print(f"✿ ❀ ✿ {option} ✿ ❀ ✿".center(terminal_width))
            else:
                print(option.center(terminal_width))

        key = get_key().lower()  # Get key input and convert to lowercase for uniformity
        if key == "w" and selected_index > 0:  # Navigate up in the menu
            selected_index -= 1
        elif key == "s" and selected_index < len(options) - 1:  # Navigate down in the menu
            selected_index += 1
        elif key == "\r" or key == "\n":  # Select an option if Enter is pressed
            if selected_index == 0:  # "Play Game" selected
                # Level selection screen
                level_selected = 0  # Track the selected level
                while True:
                    clear_screen()  # Clear the screen for level selection
                    print("Select a Level:")
                    
                    # Display level options, highlighting the selected one
                    for i, level in enumerate(level_options):
                        if i == level_selected:
                            print(f"> {level} <")  # Highlight selected level
                        else:
                            print(level)
                    
                    level_key = get_key().lower()  # Get key input for level navigation
                    if level_key == "w" and level_selected > 0:  # Move up in level selection
                        level_selected -= 1
                    elif level_key == "s" and level_selected < len(level_options) - 1:  # Move down in level selection
                        level_selected += 1
                    elif level_key == "\r" or level_key == "\n":  # Confirm level selection with Enter
                        break
                
                # List of map files corresponding to each level
                map_files = ["maps/10x20.txt", "maps/15x30.txt", "maps/20x40.txt", "maps/25x50.txt"]
                maze = load_maze(map_files[level_selected])  # Load the selected maze map
                
                # Adjust each row in the maze to ensure uniform width
                max_width = max(len(row) for row in maze)  # Find the maximum row width
                maze = [row + [' '] * (max_width - len(row)) for row in maze]  # Pad rows to uniform width
                
                play_maze(maze)  # Start the main gameplay loop with the selected maze
            elif selected_index == 1:  # "Quit" selected
                print("Goodbye!")  # Farewell message
                break  # Exit the game

# Run the main menu function if this file is executed directly
if __name__ == "__main__":
    main_menu()
