"""Simple Pygame interface.

Keys:  SPACE roll the dice | B show/hide the BFS shortest path | R restart | ESC quit

Author: Azendra (see README for the contribution table).
"""
from __future__ import annotations

import random

import pygame

from .bfs import shortest_path
from .board import Board

CELL = 64
BOARD_PX = CELL * 10
PANEL = 280


class Game:
    def __init__(self, board: Board | None = None) -> None:
        pygame.init()
        pygame.display.set_caption("Snakes & Ladders - BFS")
        self.screen = pygame.display.set_mode((BOARD_PX + PANEL, BOARD_PX))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 16)
        self.big = pygame.font.SysFont("arial", 24, bold=True)
        self.small = pygame.font.SysFont("arial", 12)
        self.board = board or Board()
        self.best = shortest_path(self.board)
        self.restart()

    def restart(self) -> None:
        self.position = 1
        self.rolls = 0
        self.show_path = False
        self.message = "Press SPACE to roll"

    def roll(self) -> None:
        if self.position == self.board.size:
            return
        value = random.randint(1, 6)
        self.rolls += 1
        target = self.position + value
        nxt = self.board.move(self.position, value)
        if nxt is None:
            self.message = f"Rolled {value}: need an exact roll"
            return
        if self.board.is_ladder(target):
            self.message = f"Rolled {value}: ladder to {nxt}!"
        elif self.board.is_snake(target):
            self.message = f"Rolled {value}: snake to {nxt}"
        else:
            self.message = f"Rolled {value}"
        self.position = nxt
        if nxt == self.board.size:
            self.message = f"Finished in {self.rolls} rolls (BFS best: {self.best.rolls})"

    def centre(self, square: int) -> tuple[int, int]:
        row, col = self.board.to_grid(square)
        return col * CELL + CELL // 2, BOARD_PX - (row * CELL + CELL // 2)

    def draw(self) -> None:
        self.screen.fill((24, 26, 33))
        for sq in range(1, self.board.size + 1):
            x, y = self.centre(sq)
            rect = pygame.Rect(x - CELL // 2, y - CELL // 2, CELL, CELL)
            on_path = self.show_path and sq in self.best.squares
            colour = (250, 220, 120) if on_path else ((236, 232, 220) if sq % 2 else (214, 208, 190))
            pygame.draw.rect(self.screen, colour, rect)
            pygame.draw.rect(self.screen, (180, 175, 160), rect, 1)
            self.screen.blit(self.small.render(str(sq), True, (40, 40, 40)), (rect.x + 4, rect.y + 3))

        for start, end in self.board.jumps.items():
            colour = (46, 160, 67) if end > start else (200, 55, 55)
            pygame.draw.line(self.screen, colour, self.centre(start), self.centre(end), 5)

        if self.show_path:
            points = [self.centre(s) for s in self.best.squares]
            pygame.draw.lines(self.screen, (30, 80, 220), False, points, 3)

        pygame.draw.circle(self.screen, (40, 90, 220), self.centre(self.position), 16)
        pygame.draw.circle(self.screen, (255, 255, 255), self.centre(self.position), 16, 2)

        lines = [
            ("Snakes & Ladders", self.big),
            ("Algorithm: BFS", self.font),
            (f"Square: {self.position}", self.font),
            (f"Your rolls: {self.rolls}", self.font),
            (f"BFS minimum: {self.best.rolls}", self.font),
            ("", self.font),
            (self.message, self.font),
            ("", self.font),
            ("SPACE  roll", self.small),
            ("B  show BFS path", self.small),
            ("R  restart", self.small),
            ("ESC  quit", self.small),
        ]
        y = 20
        for text, font in lines:
            self.screen.blit(font.render(text, True, (235, 235, 235)), (BOARD_PX + 16, y))
            y += font.get_height() + 8
        pygame.display.flip()

    def run(self) -> None:
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE:
                        self.roll()
                    elif event.key == pygame.K_b:
                        self.show_path = not self.show_path
                    elif event.key == pygame.K_r:
                        self.restart()
            self.draw()
            self.clock.tick(60)
        pygame.quit()
