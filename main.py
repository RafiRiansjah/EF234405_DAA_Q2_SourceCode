"""Entry point.

    python main.py          # open the game window
    python main.py --cli    # print the BFS answer only (no pygame needed)
"""
import sys

from snakes_ladders.bfs import shortest_path
from snakes_ladders.board import Board


def main() -> None:
    board = Board()
    if "--cli" in sys.argv:
        result = shortest_path(board)
        print("Minimum rolls:", result.rolls)
        print("Squares      :", " -> ".join(map(str, result.squares)))
        print("Dice values  :", " ".join(map(str, result.dice)))
    else:
        from snakes_ladders.ui import Game  # imported here so --cli works without pygame

        Game(board).run()


if __name__ == "__main__":
    main()
