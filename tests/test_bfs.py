from itertools import product

from snakes_ladders.bfs import shortest_path
from snakes_ladders.board import Board


def brute_force_min_rolls(board, max_depth=8):
    """Independent check: try every dice sequence of length 1, 2, 3, ..."""
    for depth in range(1, max_depth + 1):
        for rolls in product(range(1, 7), repeat=depth):
            pos = 1
            for r in rolls:
                pos = board.move(pos, r)
                if pos is None:
                    break
            if pos == board.size:
                return depth
    return None


def test_default_board_minimum_is_7():
    assert shortest_path(Board()).rolls == 7


def test_path_follows_the_rules():
    board = Board()
    result = shortest_path(board)
    pos = 1
    for roll, expected in zip(result.dice, result.squares[1:]):
        pos = board.move(pos, roll)
        assert pos == expected
    assert pos == board.size


def test_board_without_jumps():
    # 99 squares, 6 per roll: 16 rolls reach 97, one more roll of 3 finishes
    assert shortest_path(Board(100, {})).rolls == 17


def test_matches_brute_force_on_small_boards():
    boards = [
        Board(30, {3: 22, 5: 8, 11: 26, 20: 29, 17: 4, 27: 1}),
        Board(25, {2: 15, 7: 17, 14: 3, 22: 9}),
        Board(20, {}),
    ]
    for board in boards:
        assert shortest_path(board).rolls == brute_force_min_rolls(board)


def test_unreachable_board():
    # every square from 94 to 99 is a snake, so 100 can never be reached
    board = Board(100, {s: 2 for s in range(94, 100)})
    assert shortest_path(board) is None
