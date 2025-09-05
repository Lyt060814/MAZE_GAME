# maze.py

def load_maze(file_path):
    """Loads the maze layout from a text file.

    Args:
        file_path (str): Path to the maze text file.

    Returns:
        list: A 2D list representing the maze structure.
    """
    with open(file_path, 'r') as file:
        # Read each line from the file, strip any trailing whitespace, and convert it to a list of characters
        maze = [list(line.strip()) for line in file.readlines()]
    return maze  # Return the 2D list representation of the maze

def display_maze(maze, player_pos):
    """Displays the maze in the terminal with the player's current position.

    Args:
        maze (list): A 2D list representing the maze structure.
        player_pos (tuple): The current position of the player as (y, x) coordinates.
    """
    for y in range(len(maze)):
        row = ""  # Initialize an empty string to build the row
        for x in range(len(maze[0])):
            # Place the player symbol ("P") at the player's position; otherwise, use the maze character
            if (y, x) == player_pos:
                row += "P"
            else:
                row += maze[y][x]
        print(row)  # Print the constructed row

