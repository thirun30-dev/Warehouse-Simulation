import pygame
import math
from settings import *


class Renderer:

    def __init__(self, screen):
        self.screen = screen
        self._tick  = 0

        pygame.font.init()
        self.font_title = pygame.font.SysFont("Consolas", 22, bold=True)
        self.font_hdr   = pygame.font.SysFont("Consolas", 13, bold=True)
        self.font_val   = pygame.font.SysFont("Consolas", 19, bold=True)
        self.font_sm    = pygame.font.SysFont("Consolas", 11)
        self.font_lg    = pygame.font.SysFont("Consolas", 28, bold=True)

    # ------------------------------------------------------------------
    # Grid
    # ------------------------------------------------------------------

    def draw_grid(self, warehouse):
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
    # Delivery zone – pulsing neon ring
    # ------------------------------------------------------------------

    def draw_target(self, target):
        row, col  = target
        cx = col * CELL_SIZE + CELL_SIZE // 2
        cy = row * CELL_SIZE + CELL_SIZE // 2
        pulse = 0.6 + 0.4 * abs(math.sin(self._tick * 0.06))
        r = int(14 * pulse)
        pygame.draw.circle(self.screen, NEON_GREEN, (cx, cy), r)
        pygame.draw.circle(self.screen, NEON_GREEN, (cx, cy), 17, 2)

    # ------------------------------------------------------------------
    # Package – neon pink diamond
    # ------------------------------------------------------------------

    def draw_package(self, package):
        if package.picked:
            return
        cx = package.col * CELL_SIZE + CELL_SIZE // 2
        cy = package.row * CELL_SIZE + CELL_SIZE // 2
        r  = 10
        pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
        pygame.draw.polygon(self.screen, NEON_PINK, pts)
        pygame.draw.polygon(self.screen, (255, 150, 200), pts, 2)

    # ------------------------------------------------------------------
    # Status panel
    # ------------------------------------------------------------------

    def draw_panel(self, robot, package, target, mission):
        self._tick += 1

        px = GRID_WIDTH
        pygame.draw.rect(self.screen, PANEL_BG, pygame.Rect(px, 0, PANEL_WIDTH, WINDOW_HEIGHT))

        # Neon left border
        for i in range(3):
            alpha = 180 - i * 60
            s = pygame.Surface((1, WINDOW_HEIGHT), pygame.SRCALPHA)
            s.fill((*NEON_CYAN, alpha))
            self.screen.blit(s, (px + i, 0))

        # Scanline overlay
        scan = pygame.Surface((PANEL_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        for sy in range(0, WINDOW_HEIGHT, 3):
            scan.fill((0, 0, 0, 18), pygame.Rect(0, sy, PANEL_WIDTH, 1))
        self.screen.blit(scan, (px, 0))

        x = px + 22
        y = 18
        W = PANEL_WIDTH - 44   # usable width

        # ── HEADER ──────────────────────────────────────────────────
        self._hline(px + 12, y, PANEL_WIDTH - 24)
        y += 10

        title = self.font_title.render("⬡ WAREHOUSE OS", True, NEON_CYAN)
        self.screen.blit(title, (x, y))
        y += 30

        sub = self.font_sm.render("A-STAR PATHFINDING  //  REALTIME SIM", True, TEXT_DIM)
        self.screen.blit(sub, (x, y))
        y += 14

        self._hline(px + 12, y, PANEL_WIDTH - 24)
        y += 18

        # ── ROBOT STATE ─────────────────────────────────────────────
        self._key("> ROBOT STATE", x, y)
        y += 18
        fc, bg = self._state_style(robot.state)
        self._block(robot.state, x, y, W, fc, bg)
        y += 44

        # ── PACKAGE STATUS ──────────────────────────────────────────
        self._key("> PACKAGE", x, y)
        y += 18
        if package.picked:
            self._block("PICKED UP", x, y, W, NEON_ORANGE, (38, 14, 0))
        else:
            self._block("AVAILABLE", x, y, W, NEON_GREEN, (0, 28, 14))
        y += 44

        # ── PAYLOAD ─────────────────────────────────────────────────
        self._key("> PAYLOAD", x, y)
        y += 18
        if robot.carrying:
            self._block("■ CARRYING  ■", x, y, W, NEON_YELLOW, (36, 28, 0))
        else:
            self._block("--- EMPTY ---", x, y, W, TEXT_DIM, (12, 12, 22))
        y += 44

        self._hline(px + 12, y, PANEL_WIDTH - 24, TEXT_DIM)
        y += 16

        # ── COORDINATES ─────────────────────────────────────────────
        self._key("> ROBOT POSITION", x, y)
        y += 18

        coords = self.font_val.render(
            f"ROW {robot.row:02d}   COL {robot.col:02d}", True, NEON_CYAN
        )
        self.screen.blit(coords, (x, y))
        y += 34

        # ── TARGET ──────────────────────────────────────────────────
        self._key("> TARGET", x, y)
        y += 18

        tgt = self.font_val.render(
            f"ROW {target[0]:02d}   COL {target[1]:02d}", True, NEON_GREEN
        )
        self.screen.blit(tgt, (x, y))
        y += 34

        # ── PATH PROGRESS BAR ───────────────────────────────────────
        self._key("> PATH REMAINING", x, y)
        y += 18

        steps     = len(robot.path)
        max_steps = 80
        fill_w    = int(W * min(steps, max_steps) / max_steps)

        pygame.draw.rect(self.screen, (14, 22, 18), pygame.Rect(x, y, W, 12), border_radius=4)
        if fill_w > 0:
            pygame.draw.rect(self.screen, NEON_GREEN, pygame.Rect(x, y, fill_w, 12), border_radius=4)
        pygame.draw.rect(self.screen, GRID_LINE, pygame.Rect(x, y, W, 12), 1, border_radius=4)

        lbl = self.font_sm.render(f"{steps} steps", True, TEXT_DIM)
        self.screen.blit(lbl, (x + W - lbl.get_width(), y - 15))
        y += 28

        self._hline(px + 12, y, PANEL_WIDTH - 24, TEXT_DIM)
        y += 16

        # ── MISSION ─────────────────────────────────────────────────
        self._key("> MISSION", x, y)
        y += 18

        m_num = self.font_lg.render(f"# {mission:03d}", True, NEON_YELLOW)
        self.screen.blit(m_num, (x, y))

        # Completed tally mini-dots
        dot_x = x
        dot_y = y + m_num.get_height() + 8
        for i in range(min(mission - 1, 10)):
            pygame.draw.circle(self.screen, NEON_YELLOW, (dot_x + i * 18, dot_y), 5)
        y = dot_y + 20

        # ── TICKER / FOOTER ─────────────────────────────────────────
        self._hline(px + 12, WINDOW_HEIGHT - 28, PANEL_WIDTH - 24)
        tick_text = f"TICK: {self._tick:06d}   FPS: {FPS}"
        ft = self.font_sm.render(tick_text, True, TEXT_DIM)
        self.screen.blit(ft, (
            px + (PANEL_WIDTH - ft.get_width()) // 2,
            WINDOW_HEIGHT - 18
        ))

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _hline(self, x, y, width, color=None):
        c = color or NEON_CYAN
        pygame.draw.line(self.screen, c, (x, y), (x + width, y), 1)

    def _key(self, text, x, y):
        s = self.font_hdr.render(text, True, TEXT_DIM)
        self.screen.blit(s, (x, y))

    def _block(self, text, x, y, w, fg, bg):
        """Left-accented terminal block."""
        rect = pygame.Rect(x, y, w, 32)
        pygame.draw.rect(self.screen, bg, rect, border_radius=4)
        pygame.draw.rect(self.screen, fg, pygame.Rect(x, y, 3, 32), border_radius=2)
        surf = self.font_hdr.render(text, True, fg)
        self.screen.blit(surf, (x + 12, y + (32 - surf.get_height()) // 2))

    def _state_style(self, state):
        return {
            "IDLE":                (NEON_GREEN,  (0, 28, 14)),
            "MOVING_TO_PACKAGE":   (NEON_CYAN,   (0, 22, 32)),
            "MOVING_TO_DELIVERY":  (NEON_YELLOW, (34, 28, 0)),
        }.get(state, (TEXT_DIM, (12, 12, 22)))