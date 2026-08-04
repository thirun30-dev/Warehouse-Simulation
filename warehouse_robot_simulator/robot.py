"""
robot.py – Individual robot agent.

State Machine:
    IDLE → MOVING_TO_PACKAGE → PICKING_UP
        → MOVING_TO_DELIVERY → DELIVERING → (back to IDLE)
"""

import pygame
from settings import *


class Robot:

    def __init__(self, robot_id, row=0, col=0):
        self.robot_id = robot_id
        self.row      = row
        self.col      = col

        self.state    = "IDLE"
        self.carrying = False
        self.color    = ROBOT_COLORS[(robot_id - 1) % len(ROBOT_COLORS)]

        # Current task
        self.task = None

        # Planned path (list of (row, col) steps)
        self.path = []

        # Stats
        self.battery          = 100.0
        self.deliveries       = 0
        self.distance_travelled = 0
        self.waiting_time     = 0   # ticks blocked by another robot
        self.replan_count     = 0   # how many times this robot has replanned

        # Internal timers
        self._move_counter   = 0   # ticks since last step
        self._action_counter = 0   # ticks in pickup / deliver animation
        self._wait_counter   = 0   # consecutive ticks waiting → triggers replan

        # Cached font (lazy-init in draw)
        self._font = None

    # ------------------------------------------------------------------
    # Path control
    # ------------------------------------------------------------------

    def set_path(self, path):
        """Assign a new planned path and reset movement timers."""
        self.path          = list(path)
        self._move_counter = 0
        self._wait_counter = 0

    # ------------------------------------------------------------------
    # Movement
    # ------------------------------------------------------------------

    def try_move(self, collision_manager):
        """
        Attempt to advance one step along *self.path*.
        Honours the per-robot move-interval and cell reservations.
        Returns True if the robot actually moved, False otherwise.
        """
        if not self.path:
            return False

        self._move_counter += 1
        if self._move_counter < ROBOT_MOVE_INTERVAL:
            return False

        self._move_counter = 0
        next_cell = self.path[0]

        # Check if another robot owns that cell
        if collision_manager.is_reserved_by_other(self.robot_id, next_cell):
            self.waiting_time  += 1
            self._wait_counter += 1
            return False

        # Claim new cell, release old
        collision_manager.release(self.robot_id)
        collision_manager.reserve(self.robot_id, next_cell)

        self.row, self.col   = self.path.pop(0)
        self.distance_travelled += 1
        self.battery          = max(0.0, self.battery - ROBOT_BATTERY_DRAIN)
        self._wait_counter    = 0
        return True

    def needs_replan(self):
        """
        True when the robot has been stuck long enough to warrant a new path.
        Threshold is 8 ticks (≈ 1.3 s at 60 FPS with ROBOT_MOVE_INTERVAL=10)
        so alternate routes are found quickly instead of long blocking waits.
        """
        return self._wait_counter >= 8

    # ------------------------------------------------------------------
    # Drawing
    # ------------------------------------------------------------------

    def draw(self, screen):
        if self._font is None:
            self._font = pygame.font.SysFont("Consolas", 12, bold=True)

        pad  = 5
        x    = self.col * CELL_SIZE + pad
        y    = self.row * CELL_SIZE + pad
        size = CELL_SIZE - 2 * pad
        r, g, b = self.color

        # Soft glow behind robot
        glow = pygame.Surface((size + 8, size + 8), pygame.SRCALPHA)
        pygame.draw.rect(glow, (r, g, b, 45), glow.get_rect(), border_radius=12)
        screen.blit(glow, (x - 4, y - 4))

        # Main body
        body_rect = pygame.Rect(x, y, size, size)
        pygame.draw.rect(screen, self.color, body_rect, border_radius=8)

        # Inner highlight strip
        hi = pygame.Surface((size - 6, size // 2 - 2), pygame.SRCALPHA)
        hi.fill((255, 255, 255, 28))
        screen.blit(hi, (x + 3, y + 3))

        # Robot ID label
        lbl = self._font.render(str(self.robot_id), True, (0, 0, 0))
        screen.blit(lbl, (
            x + (size - lbl.get_width())  // 2,
            y + (size - lbl.get_height()) // 2,
        ))

        # Package carry indicator – small pink dot above the robot
        if self.carrying:
            cx = self.col * CELL_SIZE + CELL_SIZE // 2
            cy = self.row * CELL_SIZE + 3
            pygame.draw.circle(screen, NEON_PINK, (cx, cy), 4)
            pygame.draw.circle(screen, (255, 150, 200), (cx, cy), 4, 1)