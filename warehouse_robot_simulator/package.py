"""
package.py – Package entity.

In Phase 2 the Task object owns pickup / delivery positions.
Package is retained for backward-compat and standalone use.
"""

import random
from settings import *


class Package:

    def __init__(self, warehouse):
        self.row    = 0
        self.col    = 0
        self.picked = False

        self.spawn(warehouse)

    def spawn(self, warehouse):
        """Place the package at a random walkable, non-delivery cell."""
        for _ in range(500):
            row = random.randint(0, ROWS - 1)
            col = random.randint(0, COLS - 1)
            if warehouse.is_walkable(row, col) and (row, col) not in DELIVERY_ZONES:
                self.row    = row
                self.col    = col
                self.picked = False
                return