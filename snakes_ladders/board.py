"""Board model for Snakes & Ladders.

The board is a graph: each square 1..size is a node, and each dice roll
(1..6) is an edge to the square where the token ends up after following
any snake or ladder.

Author: Rafi (see README for the contribution table).
"""
from __future__ import annotations

from dataclasses import dataclass, field

LADDERS = {4: 14, 9: 31, 20: 38, 28: 84, 40: 59, 51: 67, 63: 81, 71: 91}
SNAKES = {17: 7, 54: 34, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 99: 78}


@dataclass
class Board:
    size: int = 100
    jumps: dict[int, int] = field(default_factory=lambda: {**LADDERS, **SNAKES})

    def is_ladder(self, square: int) -> bool:
        return self.jumps.get(square, 0) > square

    def is_snake(self, square: int) -> bool:
        return square in self.jumps and self.jumps[square] < square

    def move(self, square: int, roll: int) -> int | None:
        """Square reached after rolling ``roll``; None if it overshoots the end
        (an exact roll is needed to finish)."""
        target = square + roll
        if target > self.size:
            return None
        return self.jumps.get(target, target)

    def neighbours(self, square: int) -> list[tuple[int, int]]:
        """Graph edges from ``square`` as (roll, next_square) pairs."""
        edges = []
        for roll in range(1, 7):
            nxt = self.move(square, roll)
            if nxt is not None:
                edges.append((roll, nxt))
        return edges

    def to_grid(self, square: int, columns: int = 10) -> tuple[int, int]:
        """(row_from_bottom, column) on the zig-zag board."""
        row, col = divmod(square - 1, columns)
        if row % 2 == 1:  # every second row runs right-to-left
            col = columns - 1 - col
        return row, col
