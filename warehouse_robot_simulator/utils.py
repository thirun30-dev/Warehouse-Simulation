"""
utils.py – Shared utility functions for the Warehouse Robot Simulator.
"""


def manhattan(a, b):
    """Manhattan distance between two (row, col) tuples."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def clamp(v, lo, hi):
    """Clamp *v* to the range [lo, hi]."""
    return max(lo, min(hi, v))


def format_time(total_seconds):
    """Convert total seconds (int/float) to a MM:SS string."""
    s = int(total_seconds)
    return f"{s // 60:02d}:{s % 60:02d}"
