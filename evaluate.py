"""Evaluation: how far is a random player from the BFS optimum?

    python evaluate.py

Plays many games with random dice and compares the number of rolls with the
minimum found by BFS.  Author: Zaydan (see README).
"""
import random
import statistics
import time

from snakes_ladders.bfs import shortest_path
from snakes_ladders.board import Board

GAMES = 10_000


def play_random_game(board: Board, rng: random.Random) -> int:
    pos, rolls = 1, 0
    while pos != board.size:
        rolls += 1
        nxt = board.move(pos, rng.randint(1, 6))
        if nxt is not None:
            pos = nxt
    return rolls


def main() -> None:
    board = Board()
    t = time.perf_counter()
    best = shortest_path(board).rolls
    bfs_ms = (time.perf_counter() - t) * 1000

    rng = random.Random(2026)
    results = [play_random_game(board, rng) for _ in range(GAMES)]

    print(f"BFS minimum rolls        : {best}  (found in {bfs_ms:.3f} ms)")
    print(f"Random players ({GAMES} games)")
    print(f"  fewest rolls seen      : {min(results)}")
    print(f"  average rolls          : {statistics.mean(results):.1f}")
    print(f"  median rolls           : {statistics.median(results)}")
    print(f"  most rolls seen        : {max(results)}")
    print(f"  games as good as BFS   : {results.count(best)} ({100 * results.count(best) / GAMES:.2f}%)")
    assert min(results) >= best, "a random game beat BFS - BFS would be wrong!"


if __name__ == "__main__":
    main()
