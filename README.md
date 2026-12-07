# Tic-Tac-Toe

A simple Tic-Tac-Toe game written in Python that runs in the terminal.

## Features

- Two-player mode (take turns on the same computer)
- Play against the computer, which uses the minimax algorithm and never loses
- Choose to play as X (first) or O
- Input checking for invalid or taken squares
- Scoreboard (X wins, O wins, ties) saved to `scores.json`, so it carries over between runs

## Python Concepts Used

| Requirement | Where it's used |
|---|---|
| User input | `input()` for the game mode, X/O choice, squares, and play again |
| `if` / `elif` / `else` decisions | Checking moves, winners, ties, and game mode |
| Loops | Main game loop, replay loop, and input-retry loops |
| At least 3 functions | `print_board`, `winner`, `computer_move`, `human_move`, `play_game`, `load_scores`, `save_scores`, and more |
| List or dictionary | The board is a list of 9 squares; the scoreboard is a dictionary |
| Reading/writing a file | The scoreboard is read from and saved to `scores.json` |
| Input validation / error handling | Rejects non-numbers, out-of-range and taken squares; `try`/`except` around file reading and writing |

## How to Run

You need Python 3 installed. No extra packages are required.

```bash
python tic_tac_toe.py
```

## How to Play

The board squares are numbered 1 to 9:

```
  1 | 2 | 3
 ---+---+---
  4 | 5 | 6
 ---+---+---
  7 | 8 | 9
```

Type the number of an empty square on your turn. Get three in a row (across, down, or diagonally) to win.
