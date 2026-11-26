# Snakes & Ladders with BFS

Group project for **EF234405 Design & Analysis of Algorithms - Quiz 2**.

A Snakes & Ladders game (Python + Pygame). The board is a graph (square = node, dice roll = edge)
and **Breadth-First Search** finds the minimum number of rolls from square 1 to square 100
(7 rolls on the default board). Press `B` in the game to see the optimal path.

## Run

```bash
pip install pygame pytest
python main.py            # game window (SPACE roll, B show BFS path, R restart, ESC quit)
python main.py --cli      # print the BFS answer only
python -m pytest          # 8 tests
python evaluate.py        # BFS vs 10,000 random games
```

## Files

```
main.py                  entry point
evaluate.py              evaluation experiment
snakes_ladders/board.py  board, rules, zig-zag geometry
snakes_ladders/bfs.py    BFS shortest path
snakes_ladders/ui.py     Pygame interface
tests/                   pytest tests
```

## Contributions

| Member | Work |
|---|---|
| Muhammad Rafi Riansjah (5053251014) | `board.py`, `tests/test_board.py`, README, report: Introduction + Design |
| Muhammad Zaydan Anugrah Pratama (5053251040) | `bfs.py`, `tests/test_bfs.py`, `evaluate.py`, report: Evaluation |
| Azendra Kenar Arviant (5053251035) | `ui.py`, `main.py`, repo setup, report: Implementation + Conclusion |
