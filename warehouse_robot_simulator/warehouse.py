from settings import *

class Warehouse:
    def __init__(self):
        self.grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

        self.create_shelves()

    def create_shelves(self):
        # Horizontal shelf rows
        for row in [3, 7, 11, 15]:
            for col in range(2, 18):
                if col % 3 != 0:   # Leave gaps as aisles
                    self.grid[row][col] = 1

    def get_cell(self, row, col):
        return self.grid[row][col]

    def is_walkable(self, row, col):
        if row < 0 or row >= ROWS:
            return False

        if col < 0 or col >= COLS:
            return False

        return self.grid[row][col] != 1