import pygame
from settings import *

class Robot:

    def __init__(self, row=0, col=0):

        self.row = row
        self.col = col

        self.path = []

        self.state = "IDLE"

        self.carrying = False

        self.color = NEON_ORANGE

    def set_path(self, path):
        self.path = path

    def move(self):

        if self.path:

            next_row, next_col = self.path.pop(0)

            self.row = next_row
            self.col = next_col

    def draw(self, screen):

        padding = 6

        rect = pygame.Rect(
            self.col * CELL_SIZE + padding,
            self.row * CELL_SIZE + padding,
            CELL_SIZE - 2 * padding,
            CELL_SIZE - 2 * padding
        )

        pygame.draw.rect(
            screen,
            self.color,
            rect,
            border_radius=8
        )