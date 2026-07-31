"""
renderer.py – Warehouse scene renderer (grid, zones, tasks, paths, robots).

The right-panel dashboard is handled separately by Dashboard.
"""

import pygame
import math
from settings import *


class Renderer:

    def __init__(self, screen):
        self.screen = screen
        self._tick  = 0

        pygame.font.init()
        self.font_sm = pygame.font.SysFont("Consolas", 9, bold=True)

    # ------------------------------------------------------------------
    # Grid
    # ------------------------------------------------------------------

    def draw_grid(self, warehouse):
        """Draw floor tiles, shelf cells, and grid lines."""
        for row in range(ROWS):
            for col in range(COLS):
                x    = col * CELL_SIZE
                y    = row * CELL_SIZE
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                cell = warehouse.get_cell(row, col)

                if cell == 0:
                    pygame.draw.rect(self.screen, FLOOR_COLOR, rect)
                elif cell == 1:
                    pygame.draw.rect(self.screen, SHELF_COLOR, rect)
                    inner = pygame.Rect(x + 4, y + 4, CELL_SIZE - 8, CELL_SIZE - 8)
                    pygame.draw.rect(self.screen, SHELF_ACCENT, inner, 1)

                pygame.draw.rect(self.screen, GRID_LINE, rect, 1)

    # ------------------------------------------------------------------
    # Delivery Zones – pulsing neon rings
    # ------------------------------------------------------------------

    def draw_delivery_zones(self):
        """Render all DELIVERY_ZONES with a pulsing neon-green glow."""
        self._tick += 1
        pulse = 0.6 + 0.4 * abs(math.sin(self._tick * 0.06))
        r_inner = int(13 * pulse)

        for zone_row, zone_col in DELIVERY_ZONES:
            cx = zone_col * CELL_SIZE + CELL_SIZE // 2
            cy = zone_row * CELL_SIZE + CELL_SIZE // 2

            # Glow fill
            pygame.draw.circle(self.screen, NEON_GREEN, (cx, cy), r_inner)
            # Outer ring
            pygame.draw.circle(self.screen, NEON_GREEN, (cx, cy), 17, 2)

            # "DZ" label
            lbl = self.font_sm.render("DZ", True, (0, 0, 0))
            self.screen.blit(lbl, (cx - lbl.get_width() // 2,
                                   cy - lbl.get_height() // 2))

    # ------------------------------------------------------------------
    # Tasks / Packages
    # ------------------------------------------------------------------

    def draw_tasks(self, task_manager):
        """
        Draw a pink diamond icon at the pickup position of every task
        that has not yet been picked up.
        """
        drawn_positions = set()
        all_tasks = task_manager.pending_tasks + task_manager.active_tasks

        for task in all_tasks:
            # Only draw the package if the robot hasn't picked it up yet
            if task.status in ("COMPLETED",):
                continue
            # For IN_PROGRESS tasks, only hide the icon once robot has picked up
            # (the task stays IN_PROGRESS from pickup arrival → delivery)
            # We draw for PENDING and ASSIGNED; hide for IN_PROGRESS (already carrying)
            if task.status == "IN_PROGRESS":
                continue

            pos = task.pickup_pos
            if pos in drawn_positions:
                continue
            drawn_positions.add(pos)

            row, col = pos
            cx = col * CELL_SIZE + CELL_SIZE // 2
            cy = row * CELL_SIZE + CELL_SIZE // 2
            r  = 9
            pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
            pygame.draw.polygon(self.screen, NEON_PINK, pts)
            pygame.draw.polygon(self.screen, (255, 150, 200), pts, 2)

            # Task-ID label
            tid = self.font_sm.render(f"T{task.task_id}", True, (0, 0, 0))
            self.screen.blit(tid, (cx - tid.get_width() // 2,
                                   cy - tid.get_height() // 2))

    # ------------------------------------------------------------------
    # Ghost Paths
    # ------------------------------------------------------------------

    def draw_paths(self, robots):
        """
        Draw a faint dot-trail along each robot's planned path.
        Uses dimmed robot colour so paths are distinguishable.
        """
        for robot in robots:
            if not robot.path:
                continue
            ri, gi, bi = robot.color
            n = len(robot.path)
            for idx, (pr, pc) in enumerate(robot.path):
                # Fade from ~40% brightness at head to near-zero at tail
                fade  = max(0.05, 0.4 * (1.0 - idx / max(n, 1)))
                color = (int(ri * fade), int(gi * fade), int(bi * fade))
                cx    = pc * CELL_SIZE + CELL_SIZE // 2
                cy    = pr * CELL_SIZE + CELL_SIZE // 2
                pygame.draw.circle(self.screen, color, (cx, cy), 3)

    # ------------------------------------------------------------------
    # Robots
    # ------------------------------------------------------------------

    def draw_robots(self, robots):
        """Render every robot (delegates to Robot.draw)."""
        for robot in robots:
            robot.draw(self.screen)