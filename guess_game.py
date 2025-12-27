#!/usr/bin/env python3
"""
Simple Guess-the-Number game.

Run:
    python3 guess_game.py
"""
import random
import json
from pathlib import Path

HIGH_SCORE_FILE = Path.home() / ".guess_game_highscore.json"

def load_highscore():
    try:
        data = json.loads(HIGH_SCORE_FILE.read_text())
        return data.get("best_moves", None)
    except Exception:
        return None

def save_highscore(moves):
    try:
        HIGH_SCORE_FILE.write_text(json.dumps({"best_moves": moves}))
    except Exception:
        pass

def choose_difficulty():
    print("Choose difficulty:")
    print("  1) Easy (1-20)")
    print("  2) Medium (1-100)")
    print("  3) Hard (1-500)")
    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice == "1":
            return 1, 20
        if choice == "2":
            return 1, 100
        if choice == "3":
            return 1, 500
        print("Invalid choice. Try again.")

def play_round(low, high):
    secret = random.randint(low, high)
    moves = 0
    print(f"\nI've picked a number between {low} and {high}. Try to guess it!")
    while True:
        guess = input("Your guess (or 'q' to quit): ").strip()
        if guess.lower() in ("q", "quit", "exit"):
            return None  # signal user quit
        if not guess.isdigit():
            print("Please enter a valid number.")
            continue
        guess = int(guess)
        moves += 1
        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"Correct! You guessed it in {moves} move{'s' if moves!=1 else ''}.")
            return moves

def main():
    print("Welcome to Guess the Number!")
    best = load_highscore()
    if best:
        print(f"Current best: {best} move{'s' if best!=1 else ''}")
    low, high = choose_difficulty()
    while True:
        result = play_round(low, high)
        if result is None:
            print("Thanks for playing — goodbye!")
            break
        best = load_highscore()
        if best is None or result < best:
            print("New high score! 🎉")
            save_highscore(result)
        again = input("Play again? (y/n) ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
