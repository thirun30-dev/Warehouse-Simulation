# Screen Settings
WINDOW_WIDTH  = 1200
WINDOW_HEIGHT = 800
FPS           = 60

# Dashboard
GRID_WIDTH  = 800   # pixels reserved for the warehouse grid
PANEL_WIDTH = 400   # pixels reserved for the status panel

# Grid Settings
ROWS      = 20
COLS      = 20
CELL_SIZE = 40

# ── Cyberpunk / Terminal theme ───────────────────────────────────────
BACKGROUND   = (4, 6, 18)
DARK_BG      = BACKGROUND          # alias used by main.py

FLOOR_COLOR  = (8, 12, 26)
SHELF_COLOR  = (48, 8, 76)
SHELF_ACCENT = (100, 0, 160)
GRID_LINE    = (16, 52, 68)

# Neons
NEON_CYAN   = (0, 220, 200)
NEON_ORANGE = (255, 140, 0)
NEON_PINK   = (255, 30, 140)
NEON_GREEN  = (0, 220, 90)
NEON_YELLOW = (225, 195, 0)

# Panel UI
PANEL_BG      = (5, 7, 18)
PANEL_BORDER  = NEON_CYAN
TEXT_PRIMARY  = NEON_CYAN
TEXT_DIM      = (55, 90, 110)

# Legacy / compatibility
WHITE  = (245, 245, 245)
BLACK  = (30, 30, 30)
GRAY   = (28, 55, 72)

BLUE   = NEON_CYAN
GREEN  = NEON_GREEN
YELLOW = NEON_YELLOW
BROWN  = SHELF_COLOR
RED    = NEON_PINK

ACCENT_BLUE   = NEON_CYAN
ACCENT_GREEN  = NEON_GREEN
ACCENT_YELLOW = NEON_YELLOW
ACCENT_RED    = NEON_PINK

# ── Additional neons ─────────────────────────────────────────────────
NEON_PURPLE = (180,  80, 255)
NEON_BLUE   = ( 30, 120, 255)

# ── Phase 2 – Fleet Settings ─────────────────────────────────────────
N_ROBOTS            = 3          # default fleet size
TASK_SPAWN_INTERVAL = 180        # ticks between auto-generated tasks
MAX_TASKS_IN_QUEUE  = 10         # cap on pending tasks
ROBOT_MOVE_INTERVAL = 10         # move 1 cell every N ticks  (~6 cells/s at 60 FPS)
PICKUP_TICKS        = 15         # animation ticks for picking up a package
DELIVER_TICKS       = 15         # animation ticks for completing a delivery
ROBOT_BATTERY_DRAIN = 0.02       # battery % lost per step

# Fixed delivery bays (row, col) – three drop-off zones along the bottom
DELIVERY_ZONES = [(18, 2), (18, 10), (18, 17)]

# Per-robot colour palette – index by (robot_id - 1)
ROBOT_COLORS = [
    (255, 140,   0),   # R1 – neon orange
    (  0, 220, 200),   # R2 – neon cyan
    (255,  30, 140),   # R3 – neon pink
    (  0, 220,  90),   # R4 – neon green
    (180,  80, 255),   # R5 – neon purple
]

# State badge colours  {state: (foreground, background)}
STATE_COLORS = {
    "IDLE":                 (( 0, 220,  90), ( 0, 28, 14)),
    "TASK_ASSIGNED":        (( 0, 220, 200), ( 0, 22, 32)),
    "MOVING_TO_PACKAGE":    (( 0, 220, 200), ( 0, 22, 32)),
    "PICKING_UP":           ((225, 195,  0), (34, 28,  0)),
    "MOVING_TO_DELIVERY":   ((225, 195,  0), (34, 28,  0)),
    "DELIVERING":           ((255,  30, 140), (38, 0, 22)),
    "TASK_COMPLETE":        (( 0, 220,  90), ( 0, 28, 14)),
}