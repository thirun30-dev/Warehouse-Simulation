import random
from settings import *


class Package:

    def __init__(self, warehouse):

        self.row = 0
        self.col = 0
        self.picked = False

        self.spawn(warehouse)

    def spawn(self, warehouse):

        while True:

            row = random.randint(0, ROWS - 1)
            col = random.randint(0, COLS - 1)

            if warehouse.is_walkable(row, col):

                self.row = row
                self.col = col
                self.picked = False
                break