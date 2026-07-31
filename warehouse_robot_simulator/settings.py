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