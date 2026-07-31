"""
dashboard.py – Right-panel fleet status renderer.

Draws the cyberpunk dashboard panel:
  • Fleet KPI boxes (deliveries, throughput, utilization, …)
  • Per-robot status cards (state badge, battery bar, task info, stats)
  • Footer with FPS and tick counter
"""

import pygame
import math
from settings import *


class Dashboard:

    def __init__(self, screen):
        self.screen = screen
        self._tick  = 0

        pygame.font.init()
        self.font_title = pygame.font.SysFont("Consolas", 18, bold=True)
        self.font_hdr   = pygame.font.SysFont("Consolas", 12, bold=True)
        self.font_val   = pygame.font.SysFont("Consolas", 15, bold=True)
        self.font_sm    = pygame.font.SysFont("Consolas", 10)
        self.font_md    = pygame.font.SysFont("Consolas", 13, bold=True)
        self.font_lg    = pygame.font.SysFont("Consolas", 22, bold=True)

    # ------------------------------------------------------------------
    # Main draw entry-point
    # ------------------------------------------------------------------

    def draw(self, robots, analytics, task_manager, fps_actual):
        self._tick += 1
        px = GRID_WIDTH
        W  = PANEL_WIDTH
        H  = WINDOW_HEIGHT

        # ── Panel background ────────────────────────────────────────
        pygame.draw.rect(self.screen, PANEL_BG, pygame.Rect(px, 0, W, H))

        # Neon left border (3-px gradient)
        for i in range(3):
            alpha = 200 - i * 65
            s = pygame.Surface((1, H), pygame.SRCALPHA)
            s.fill((*NEON_CYAN, alpha))
            self.screen.blit(s, (px + i, 0))

        # CRT scanline overlay
        scan = pygame.Surface((W, H), pygame.SRCALPHA)
        for sy in range(0, H, 4):
            scan.fill((0, 0, 0, 10), pygame.Rect(0, sy, W, 1))
        self.screen.blit(scan, (px, 0))

        x  = px + 18
        y  = 14
        uw = W - 36   # usable card width

        # ── Header ──────────────────────────────────────────────────
        self._hline(px + 10, y, W - 20)
        y += 8
        title = self.font_title.render("⬡ FLEET  COMMAND", True, NEON_CYAN)
        self.screen.blit(title, (x, y))
        y += 24
        sub = self.font_sm.render(
            "MULTI-ROBOT  //  A* PATHFINDING  //  60 FPS", True, TEXT_DIM
        )
        self.screen.blit(sub, (x, y))
        y += 12
        self._hline(px + 10, y, W - 20)
        y += 12

        # ── Fleet KPI rows ──────────────────────────────────────────
        self._kpi_row(x, y, uw, [
            ("DELIVERIES",  str(analytics.total_deliveries),             NEON_GREEN),
            ("PENDING",     str(len(task_manager.pending_tasks)),        NEON_YELLOW),
            ("DISTANCE",    str(analytics.total_distance),               NEON_CYAN),
        ])
        y += 60

        self._kpi_row(x, y, uw, [
            ("THROUGHPUT",  f"{analytics.throughput:.1f}/min",           NEON_ORANGE),
            ("UTIL.",       f"{analytics.utilization * 100:.0f}%",       NEON_PINK),
            ("SIM TIME",    analytics.format_sim_time(),                 NEON_CYAN),
        ])
        y += 64

        self._hline(px + 10, y, W - 20, TEXT_DIM)
        y += 10

        avg_lbl = self.font_sm.render(
            f"AVG DELIVERY: {analytics.format_avg_delivery()}   "
            f"WAIT EVENTS: {analytics.wait_events}",
            True, TEXT_DIM,
        )
        self.screen.blit(avg_lbl, (x, y))
        y += 14

        self._hline(px + 10, y, W - 20, TEXT_DIM)
        y += 10

        # ── Section label ────────────────────────────────────────────
        lbl = self.font_hdr.render("▸ ROBOT FLEET STATUS", True, TEXT_DIM)
        self.screen.blit(lbl, (x, y))
        y += 18

        # ── Per-robot cards ──────────────────────────────────────────
        CARD_H = 108
        GAP    = 8
        for robot in robots:
            self._draw_robot_card(robot, x, y, uw, CARD_H)
            y += CARD_H + GAP

        # ── Footer ───────────────────────────────────────────────────
        self._hline(px + 10, H - 26, W - 20)
        footer = self.font_sm.render(
            f"FPS: {fps_actual:3d}   TICK: {self._tick:06d}", True, TEXT_DIM
        )
        self.screen.blit(
            footer,
            (px + (W - footer.get_width()) // 2, H - 17),
        )

    # ------------------------------------------------------------------
    # Robot Card
    # ------------------------------------------------------------------

    def _draw_robot_card(self, robot, x, y, w, h):
        col    = robot.color
        r, g, b = col

        # Card background tint
        bg = pygame.Surface((w, h), pygame.SRCALPHA)
        bg.fill((r, g, b, 14))
        self.screen.blit(bg, (x, y))

        # Card border
        brd = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(brd, (r, g, b, 90), brd.get_rect(), 1, border_radius=6)
        self.screen.blit(brd, (x, y))

        # Left colour stripe
        pygame.draw.rect(self.screen, col, pygame.Rect(x, y, 4, h), border_radius=2)

        ix = x + 14   # inner x

        # Robot ID
        id_surf = self.font_md.render(f"R{robot.robot_id}", True, col)
        self.screen.blit(id_surf, (ix, y + 7))

        # State badge
        state_fc, state_bg = STATE_COLORS.get(robot.state, (TEXT_DIM, (12, 12, 22)))
        state_text = robot.state.replace("_", " ")
        badge_surf = pygame.Surface((w - 60, 18), pygame.SRCALPHA)
        badge_surf.fill((*state_bg, 220))
        self.screen.blit(badge_surf, (ix + 38, y + 8))
        st = self.font_hdr.render(state_text, True, state_fc)
        self.screen.blit(st, (ix + 42, y + 10))

        # Task info line
        if robot.task:
            pk = robot.task.pickup_pos
            dz = robot.task.delivery_pos
            info = f"T#{robot.task.task_id}  PK({pk[0]},{pk[1]})→DZ({dz[0]},{dz[1]})"
        else:
            info = "No active task"
        inf_surf = self.font_sm.render(info, True, TEXT_DIM)
        self.screen.blit(inf_surf, (ix, y + 28))

        # Battery label + bar
        self.screen.blit(self.font_sm.render("BAT", True, TEXT_DIM), (ix, y + 44))
        bar_x  = ix + 28
        bar_w  = w - 60
        bar_h  = 8
        pct    = max(0.0, robot.battery / 100.0)
        bat_fc = NEON_GREEN if pct > 0.5 else NEON_YELLOW if pct > 0.2 else NEON_PINK

        pygame.draw.rect(self.screen, (18, 28, 22),
                         pygame.Rect(bar_x, y + 45, bar_w, bar_h), border_radius=3)
        if pct > 0:
            pygame.draw.rect(self.screen, bat_fc,
                             pygame.Rect(bar_x, y + 45, int(bar_w * pct), bar_h),
                             border_radius=3)
        pygame.draw.rect(self.screen, GRID_LINE,
                         pygame.Rect(bar_x, y + 45, bar_w, bar_h), 1, border_radius=3)

        pct_lbl = self.font_sm.render(f"{robot.battery:.0f}%", True, bat_fc)
        self.screen.blit(pct_lbl, (bar_x + bar_w + 4, y + 44))

        # Stats mini-row
        stat_y = y + 62
        stats  = [
            ("DIST",  str(robot.distance_travelled)),
            ("DONE",  str(robot.deliveries)),
            ("WAIT",  str(robot.waiting_time)),
            ("PATH",  str(len(robot.path))),
        ]
        sw = (w - 14) // len(stats)
        for i, (k, v) in enumerate(stats):
            sx = ix + i * sw
            self.screen.blit(self.font_sm.render(k,  True, TEXT_DIM), (sx, stat_y))
            self.screen.blit(self.font_hdr.render(v, True, col),      (sx, stat_y + 12))

        # Path progress bar (bottom of card)
        prog_y  = y + h - 10
        max_s   = 60
        fill_px = int((w - 8) * min(len(robot.path), max_s) / max_s)
        pygame.draw.rect(self.screen, (14, 22, 18),
                         pygame.Rect(x + 4, prog_y, w - 8, 6), border_radius=2)
        if fill_px > 0:
            pygame.draw.rect(self.screen, col,
                             pygame.Rect(x + 4, prog_y, fill_px, 6), border_radius=2)

    # ------------------------------------------------------------------
    # KPI grid
    # ------------------------------------------------------------------

    def _kpi_row(self, x, y, w, items):
        n  = len(items)
        bw = (w - (n - 1) * 6) // n
        for i, (label, value, color) in enumerate(items):
            self._kpi_box(x + i * (bw + 6), y, bw, 50, label, value, color)

    def _kpi_box(self, x, y, w, h, label, value, color):
        r, g, b = color
        bg = pygame.Surface((w, h), pygame.SRCALPHA)
        bg.fill((r, g, b, 15))
        self.screen.blit(bg, (x, y))
        brd = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(brd, (r, g, b, 100), brd.get_rect(), 1, border_radius=4)
        self.screen.blit(brd, (x, y))
        lbl = self.font_sm.render(label, True, TEXT_DIM)
        val = self.font_val.render(value, True, color)
        self.screen.blit(lbl, (x + (w - lbl.get_width()) // 2, y + 6))
        self.screen.blit(val, (x + (w - val.get_width()) // 2, y + 22))

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _hline(self, x, y, width, color=None):
        c = color or NEON_CYAN
        pygame.draw.line(self.screen, c, (x, y), (x + width, y), 1)
