# utilities.py

import os  # Import os module for clearing the screen
import sys  # Import sys module for handling standard input
import termios  # Import termios module for terminal I/O control
import tty  # Import tty module for terminal control

def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')  # Use 'cls' for Windows and 'clear' for other systems

def get_key():
    """Reads a single character from standard input without requiring Enter.

    Returns:
        str: The character input by the user.
    """
    fd = sys.stdin.fileno()  # Get the file descriptor for standard input
    old_settings = termios.tcgetattr(fd)  # Save the current terminal settings
    try:
        tty.setraw(fd)  # Set the terminal to raw mode to capture single keystrokes
        ch = sys.stdin.read(1)  # Read one character from standard input
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)  # Restore original terminal settings
    return ch  # Return the character read

def load_logo(filename="logo.txt"):
    """Loads ASCII art logo from a text file.

    Args:
        filename (str): The filename containing the logo (default is "logo.txt").

    Returns:
        str: The contents of the logo file as a string.
    """
    with open(filename, 'r') as file:
        logo = file.read()  # Read the entire contents of the file into a string
    return logo  # Return the logo as a string

