"""Build Report.pdf.  Run from the repository root:  python docs/build_report.py"""
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (Image, KeepTogether, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

GITHUB = "https://github.com/&lt;your-team&gt;/snakes-ladders-bfs"  # TODO: replace with the real URL

ss = getSampleStyleSheet()
body = ParagraphStyle("body", parent=ss["BodyText"], fontSize=10.5, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=5)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=14, spaceBefore=10, spaceAfter=5)
title = ParagraphStyle("title", parent=ss["Title"], fontSize=20, leading=24, spaceAfter=4)
centre = ParagraphStyle("centre", parent=body, alignment=TA_CENTER, spaceAfter=3)
cell = ParagraphStyle("cell", parent=body, fontSize=9, leading=11.5, alignment=0, spaceAfter=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")
code = ParagraphStyle("code", fontName="Courier", fontSize=8.8, leading=11.4)
caption = ParagraphStyle("cap", parent=centre, fontSize=9, textColor=colors.HexColor("#444444"))


def P(t, s=body):
    return Paragraph(t, s)


def table(rows, widths):
    data = [[Paragraph(str(c), cellb if i == 0 else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#999999")),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8edf5")),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(2 * cm, 1.2 * cm, "EF234405 DAA - Quiz 2 - Snakes & Ladders with BFS")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


S = [
    P("Snakes &amp; Ladders Solved with BFS", title),
    P("Design and Analysis of Algorithms (EF234405) - Quiz 2 Report - 2026/2027 term 1", centre),
    P(f"Source code: {GITHUB}", centre), Spacer(1, 4),
    table([["Name", "Student ID"],
           ["Muhammad Rafi Riansjah", "5053251014"],
           ["Muhammad Zaydan Anugrah Pratama", "5053251040"],
           ["Azendra Kenar Arviant", "5053251035"]], [9 * cm, 4 * cm]),

    P("1. Introduction", h1),
    P("We built a playable <b>Snakes &amp; Ladders</b> game in Python (Pygame). It uses <b>Breadth-First "
      "Search (BFS)</b> to compute the minimum number of dice rolls needed to finish the game and shows the "
      "optimal path on the board. The game is a natural fit for BFS: the board is a graph and every dice roll "
      "costs the same."),

    P("2. Design", h1),
    P("<b>Graph model.</b> Each square 1..100 is a vertex. For every square s and die value d (1 to 6) with "
      "s + d &lt;= 100 there is an edge from s to the square where the token ends up, which is the other end if "
      "s + d has a snake or ladder and s + d otherwise. The token must land on square 100 with an exact roll, "
      "so overshooting is not a legal move. Each vertex has at most 6 edges, so |E| &lt;= 6|V|."),
    P("<b>Why BFS.</b> All edges have equal cost (one roll). BFS reaches vertices in order of increasing "
      "number of edges, so the first time it reaches square 100 it has used the fewest rolls. It needs only a "
      "queue, which makes it simpler than Dijkstra and, unlike DFS, it guarantees the shortest path."),
    Preformatted(
        "BFS(board):\n"
        "    parent[1] <- NIL;  enqueue 1\n"
        "    while queue not empty:\n"
        "        u <- dequeue\n"
        "        if u = 100: stop\n"
        "        for d <- 1..6:\n"
        "            v <- MOVE(u, d)              // apply snake/ladder, NIL if overshoot\n"
        "            if v != NIL and v not visited:\n"
        "                parent[v] <- (u, d);  enqueue v\n"
        "    rebuild the path from parent[] (100 back to 1)", code),
    Spacer(1, 4),
    P("<b>Complexity.</b> Each vertex enters the queue once and examines at most 6 edges, so the time is "
      "O(V + E) = O(V) and the space is O(V)."),
    KeepTogether([Image("docs/board_path.png", width=7.4 * cm, height=7.4 * cm),
                  P("Figure 1. Default board and the BFS path 1, 14, 16, 22, 84, 88, 94, 100 (7 rolls).", caption)]),

    P("3. Implementation", h1),
    table([["File", "Role"],
           ["board.py", "Board data, rules (jumps, exact finish) and zig-zag square-to-grid mapping"],
           ["bfs.py", "BFS shortest path with path reconstruction (uses <font face='Courier'>collections.deque</font>)"],
           ["ui.py / main.py", "Pygame window and entry point; SPACE rolls, B shows the BFS path, R restarts"],
           ["tests/, evaluate.py", "8 pytest tests and the evaluation experiment"]],
          [3.8 * cm, 13 * cm]),
    Spacer(1, 4),
    P(f"The algorithm code does not import Pygame, so it runs in the game, in the tests and in "
      f"<font face='Courier'>python main.py --cli</font>. The project is on GitHub ({GITHUB}); each member "
      "committed their own files, so individual contributions appear in the history."),

    P("4. Evaluation", h1),
    P("<b>Correctness.</b> All 8 pytest tests pass. They check the rules (ladders, snakes, exact finish), the "
      "board geometry, that the returned path obeys the rules, a board without jumps (17 rolls), an "
      "unreachable board, and that BFS gives the same answer as an independent brute-force search over all "
      "dice sequences on three small boards."),
    P("<b>Optimal versus random play.</b> We simulated 10,000 games with random dice on the default board "
      "(<font face='Courier'>evaluate.py</font>):"),
    table([["Measure", "Rolls"],
           ["BFS minimum (computed in about 0.14 ms)", "7"],
           ["Fewest rolls in any random game", "7"],
           ["Average random game", "59.0"],
           ["Median random game", "46"],
           ["Longest random game", "500"],
           ["Random games that matched BFS", "2 of 10,000 (0.02%)"]],
          [10 * cm, 6 * cm]),
    Spacer(1, 4),
    P("No random game beat 7 rolls, which supports BFS being optimal, while a typical player needs about "
      "eight times as many rolls as the optimum. <b>Limitation:</b> BFS gives the best <i>possible</i> result "
      "assuming the player could pick each die value; with a real random die the number of rolls is "
      "uncertain, and analysing the expected length would need a probabilistic model."),

    P("5. Conclusion", h1),
    P("Modelling Snakes &amp; Ladders as an unweighted graph makes BFS a correct and efficient solution, "
      "O(V + E) time. The tests and the simulation agree with it: the minimum on the default board is 7 "
      "rolls, and no random game did better. Possible extensions are several players and loading custom boards."),

    P("6. Member contributions", h1),
    table([["Member", "Work", "Report"],
           ["Muhammad Rafi Riansjah", "board.py, tests/test_board.py, README", "Introduction, Design"],
           ["Muhammad Zaydan Anugrah Pratama", "bfs.py, tests/test_bfs.py, evaluate.py", "Evaluation"],
           ["Azendra Kenar Arviant", "ui.py, main.py, repository setup", "Implementation, Conclusion"]],
          [5.4 * cm, 7 * cm, 4.4 * cm]),
]

doc = SimpleDocTemplate("Report.pdf", pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                        topMargin=1.8 * cm, bottomMargin=1.8 * cm,
                        title="Snakes & Ladders with BFS - DAA Quiz 2", author="DAA group")
doc.build(S, onFirstPage=footer, onLaterPages=footer)
print("Report.pdf written")
