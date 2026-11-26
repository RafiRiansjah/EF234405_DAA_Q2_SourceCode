"""Breadth-First Search on the Snakes & Ladders graph.

Every roll costs one move, so all edges have equal weight and BFS finds the
minimum number of rolls.  Time O(V + E) with E <= 6V, space O(V).

Author: Zaydan (see README for the contribution table).
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass

from .board import Board


@dataclass(frozen=True)
class PathResult:
    rolls: int          # minimum number of dice rolls
    squares: list[int]  # squares where the token stops, from 1 to the last square
    dice: list[int]     # dice value used at each step


def shortest_path(board: Board, start: int = 1) -> PathResult | None:
    """Fewest-rolls path from ``start`` to the last square, or None if unreachable."""
    goal = board.size
    parent = {start: None}            # square -> (previous square, roll)
    queue = deque([start])

    while queue:
        current = queue.popleft()
        if current == goal:
            break
        for roll, nxt in board.neighbours(current):
            if nxt not in parent:     # first visit = shortest distance
                parent[nxt] = (current, roll)
                queue.append(nxt)

    if goal not in parent:
        return None

    squares, dice, node = [goal], [], goal
    while parent[node] is not None:
        prev, roll = parent[node]
        squares.append(prev)
        dice.append(roll)
        node = prev
    squares.reverse()
    dice.reverse()
    return PathResult(len(dice), squares, dice)
