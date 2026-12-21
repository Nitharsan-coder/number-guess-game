# Number Guessing Game Using Python

## Project Overview

A command-line Number Guessing Game developed using Python. The player attempts to guess a secret number between 1 and 100 within a limited number of attempts.

The game provides two difficulty levels, Easy and Hard, and gives feedback based on the player's guesses.

## Features

- Number guessing between 1 and 100.
- Easy and Hard difficulty levels.
- Limited guessing attempts.
- Feedback for guesses that are too high or too low.
- Display of remaining attempts.
- Winning and losing messages.
- ASCII art for the game logo.
- Modular programming using separate Python files.

## Technologies Used

- Python
- Visual Studio Code

## Python Concepts Used

- Variables and data types
- Conditional statements (if, elif, else)
- While loops
- User-defined functions
- User input
- F-strings
- Break statement
- Modules and imports
- Modular programming

## Project Structure

    number-guessing-game-python/
    ├── Main.py
    ├── Easy.py
    ├── Hard.py
    ├── Art.py
    └── README.md

## File Description

| File | Description |
|------|-------------|
| Main.py | Handles game initialization and difficulty selection. |
| Easy.py | Contains the Easy difficulty game logic. |
| Hard.py | Contains the Hard difficulty game logic. |
| Art.py | Contains the ASCII art logo. |
| README.md | Contains project documentation. |

## How to Play

1. Start the game.
2. Select Easy or Hard difficulty.
3. Enter a number between 1 and 100.
4. Receive feedback based on your guess.
5. Continue guessing within the available attempts.
6. Guess the correct number to win the game.

## How to Run

1. Clone or download the repository.
2. Open the project folder in Visual Studio Code.
3. Ensure Python is installed.
4. Execute the following command:

    python Main.py

## Sample Output

    Welcome to the Number Guessing Game!
    I'm thinking of a number between 1 and 100.

    Choose a difficulty: hard

    Make a guess: 40
    Too low!
    Guess again.

    Make a guess: 90
    Too high!
    Guess again.

    Make a guess: 76
    You got it! The answer was 76.

## Learning Outcomes

- Implementing interactive game logic.
- Understanding loops and conditional statements.
- Working with user-defined functions.
- Managing limited attempts using counters.
- Importing and using Python modules.
- Organizing programs using modular programming.

## Future Enhancements

- Input validation.
- Replay option.
- Score tracking system.
- Additional difficulty levels.
- Graphical user interface (GUI).

## Author

Nitharsan Ramesh
