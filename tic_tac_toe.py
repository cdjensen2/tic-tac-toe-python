# AI DEVELOPMENT LOG
#
# Copilot Prompt 1: Help me create a simple tic tac toe game between two people in python, no added features or anything beyond the game yet
#
# Copilot Prompt 2: Help me add a play again feature
#
# Copilot Prompt 3: Help me add a bot feature so you can choose between playing against other individuals or against a bot
#
# Copilot Prompt 4: Help me add a quit feature to close the game entirely
#
# Copilot Prompt 5: Help me fix this code so that when I reset, it stays in menu just resets the scores.
#
# One problem or bug I encountered: When adding the reset to the scores, it took me out of the menu which meant you couldn't quit or see that the scores reset
#
# How I fixed it: I added a loop inside of the game loop to send you back to the menu after resetting.
#
# One change I made myself without Copilot: I added a score tracker that you can reset so if you're playing against someone you can see how many games you've won comparably to the person you're playing against
#
# One feature of my project that I am most proud of: Being able to play a bot. When coming into this project I knew I wanted to make a bot feature, but couldn't think of how I might be able to do that. Then I found out about minimax which is what I use for my bot.

"""Tic-Tac-Toe in the terminal.

Play against a friend (2 players) or against the computer.
The computer uses the minimax algorithm, so it never loses.
Results are saved to scores.json so the scoreboard carries over between runs.
"""

import json
import os
import random

SCORES_FILE = "scores.json"

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def load_scores():
    """Read the saved scoreboard, or start a new one if there isn't one."""
    default = {"X": 0, "O": 0, "Ties": 0}
    if not os.path.exists(SCORES_FILE):
        return default
    try:
        with open(SCORES_FILE, "r") as f:
            scores = json.load(f)
        for key in default:
            scores.setdefault(key, 0)
        return scores
    except (json.JSONDecodeError, OSError):
        print("Couldn't read the scoreboard file, starting a new one.")
        return default


def save_scores(scores):
    """Write the scoreboard to a file so it's kept for next time."""
    try:
        with open(SCORES_FILE, "w") as f:
            json.dump(scores, f, indent=2)
    except OSError:
        print("Couldn't save the scoreboard.")


def print_scores(scores):
    print("Scoreboard:")
    print(f"  X wins: {scores['X']}   O wins: {scores['O']}   Ties: {scores['Ties']}")
    print()


def print_board(board):
    """Show the board. Empty squares show their number (1-9)."""
    cells = [board[i] if board[i] != " " else str(i + 1) for i in range(9)]
    print()
    for row in range(3):
        a, b, c = cells[row * 3:row * 3 + 3]
        print(f"  {a} | {b} | {c}")
        if row < 2:
            print(" ---+---+---")
    print()


def winner(board):
    """Return 'X' or 'O' if someone has three in a row, otherwise None."""
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_full(board):
    return " " not in board


def available_moves(board):
    return [i for i in range(9) if board[i] == " "]


def minimax(board, player, computer, human):
    """Score the board from the computer's point of view."""
    win = winner(board)
    if win == computer:
        return 1
    if win == human:
        return -1
    if is_full(board):
        return 0

    scores = []
    for move in available_moves(board):
        board[move] = player
        next_player = human if player == computer else computer
        scores.append(minimax(board, next_player, computer, human))
        board[move] = " "
    return max(scores) if player == computer else min(scores)


def computer_move(board, computer, human):
    """Pick the best move; break ties randomly so games vary."""
    best_score = -2
    best_moves = []
    for move in available_moves(board):
        board[move] = computer
        score = minimax(board, human, computer, human)
        board[move] = " "
        if score > best_score:
            best_score, best_moves = score, [move]
        elif score == best_score:
            best_moves.append(move)
    return random.choice(best_moves)


def human_move(board, player):
    """Ask the player for a square until they give a valid one."""
    while True:
        choice = input(f"Player {player}, choose a square (1-9): ").strip()
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Please type a number from 1 to 9.")
            continue
        move = int(choice) - 1
        if board[move] != " ":
            print("That square is taken. Try another.")
            continue
        return move


def choose_mode():
    print("Game modes:")
    print("  1) Two players")
    print("  2) Play against the computer")
    while True:
        choice = input("Choose a mode (1 or 2): ").strip()
        if choice in ("1", "2"):
            return choice


def play_game(mode):
    board = [" "] * 9
    human, computer = "X", "O"
    if mode == "2":
        pick = input("Do you want to be X (goes first) or O? ").strip().upper()
        if pick == "O":
            human, computer = "O", "X"

    current = "X"
    while True:
        print_board(board)
        if mode == "2" and current == computer:
            move = computer_move(board, computer, human)
            print(f"Computer plays square {move + 1}.")
        else:
            move = human_move(board, current)
        board[move] = current

        win = winner(board)
        if win:
            print_board(board)
            if mode == "2":
                print("You win!" if win == human else "The computer wins!")
            else:
                print(f"Player {win} wins!")
            return win
        if is_full(board):
            print_board(board)
            print("It's a tie!")
            return None
        current = "O" if current == "X" else "X"


def reset_scores():
    """Set every score back to zero and save it."""
    scores = {"X": 0, "O": 0, "Ties": 0}
    save_scores(scores)
    print("Scoreboard has been reset.")
    return scores


def after_game_menu():
    """Ask what to do next and return the choice ('1'-'4')."""
    print("What next?")
    print("  1) Play again")
    print("  2) Reset scoreboard")
    print("  3) Change game mode")
    print("  4) Quit")
    while True:
        choice = input("Choose 1-4: ").strip()
        if choice in ("1", "2", "3", "4"):
            return choice
        print("Please type 1, 2, 3, or 4.")


def main():
    print("Welcome to Tic-Tac-Toe!")
    scores = load_scores()
    print_scores(scores)
    mode = choose_mode()
    while True:
        result = play_game(mode)
        if result is None:
            scores["Ties"] += 1
        else:
            scores[result] += 1
        save_scores(scores)
        print_scores(scores)

        # Keep showing the menu until the player starts a new game or quits.
        while True:
            choice = after_game_menu()
            if choice == "2":
                scores = reset_scores()
                print_scores(scores)
            elif choice == "3":
                mode = choose_mode()
                break
            else:
                break

        if choice == "4":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
