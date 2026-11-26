"""Draw the default board with the BFS path (figure for the report)."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from snakes_ladders.bfs import shortest_path
from snakes_ladders.board import Board

board = Board()
result = shortest_path(board)


def centre(sq):
    r, c = board.to_grid(sq)
    return c + 0.5, r + 0.5


fig, ax = plt.subplots(figsize=(6, 6), dpi=160)
for sq in range(1, 101):
    x, y = centre(sq)
    on_path = sq in result.squares
    face = "#fde68a" if on_path else ("#ece8dc" if sq % 2 else "#d6d0be")
    ax.add_patch(Rectangle((x - .5, y - .5), 1, 1, fc=face, ec="#b4afa0"))
    ax.text(x - .44, y + .36, str(sq), fontsize=6, va="center", color="#333")
for a, b in board.jumps.items():
    (x1, y1), (x2, y2) = centre(a), centre(b)
    ax.plot([x1, x2], [y1, y2], color="#2ea043" if b > a else "#c83737", lw=2, alpha=.8)
pts = [centre(s) for s in result.squares]
ax.plot(*zip(*pts), color="#1f4fd8", lw=2.2, marker="o", ms=4)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(f"BFS shortest path: {result.rolls} rolls (green = ladder, red = snake)", fontsize=9)
fig.tight_layout()
fig.savefig("docs/board_path.png")
print("ok")
