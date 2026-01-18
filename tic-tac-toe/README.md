# Tic-Tac-Toe Game

This project is an interactive Tic-Tac-Toe game where the user plays as 'X' and the AI plays as 'O'. The AI uses the Minimax algorithm to determine the best moves.

## Project Structure

```
tic-tac-toe
├── src
│   ├── game.py       # Main logic for the interactive game
│   ├── minimax.py    # Implementation of the Minimax algorithm
│   └── utils.py      # Utility functions for game operations
└── README.md         # Documentation for the project
```

## Requirements

- Python 3.x

## How to Run the Game

1. Clone the repository or download the project files.
2. Navigate to the `tic-tac-toe/src` directory.
3. Run the game using the following command:

   ```
   python game.py
   ```

4. Follow the on-screen instructions to play the game.

## Gameplay

- You will play as 'X' and the AI will play as 'O'.
- Enter your move by specifying the position on the board (0-8) corresponding to the following layout:

```
 0 | 1 | 2
-----------
 3 | 4 | 5
-----------
 6 | 7 | 8
```

- The game will continue until there is a winner or the board is full.

## License

This project is licensed under the MIT License.