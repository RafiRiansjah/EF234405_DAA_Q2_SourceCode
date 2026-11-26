from snakes_ladders.board import Board


def test_ladder_and_snake():
    b = Board()
    assert b.move(1, 3) == 14   # square 4 is a ladder to 14
    assert b.move(14, 3) == 7   # square 17 is a snake to 7
    assert b.move(10, 4) == 14  # square 14 has no snake or ladder


def test_exact_roll_needed_to_finish():
    b = Board()
    assert b.move(99, 2) is None
    assert b.move(98, 2) == 100


def test_zigzag_geometry():
    b = Board()
    assert b.to_grid(1) == (0, 0)
    assert b.to_grid(10) == (0, 9)
    assert b.to_grid(11) == (1, 9)
    assert b.to_grid(100) == (9, 0)
