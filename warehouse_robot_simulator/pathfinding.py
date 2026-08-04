"""
pathfinding.py – A* path-planning for the warehouse grid.

Two entry-points:
    astar(warehouse, start, goal)
        Plain A* that only avoids static shelves.  Used for initial
        task assignment (when no robots are moving yet).

    astar_avoid(warehouse, start, goal, reserved_cells, own_id)
        Cooperative A* that also treats cells reserved by *other* robots
        as temporarily blocked.  Used for all mid-task replanning so that
        robots naturally find alternate routes around each other.
        If the avoidance search finds no path (completely boxed in) it
        falls back to plain A* so the robot can at least make progress.
"""

import heapq


# ──────────────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────────────

def heuristic(a, b):
    """Manhattan distance heuristic."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def _neighbors(row, col):
    """Four-directional grid neighbours."""
    return [
        (row - 1, col),
        (row + 1, col),
        (row,     col - 1),
        (row,     col + 1),
    ]


# ──────────────────────────────────────────────────────────────────────
# Plain A* (static obstacles only)
# ──────────────────────────────────────────────────────────────────────

def astar(warehouse, start, goal):
    """
    Find the shortest path from *start* to *goal* avoiding shelves only.
    Returns a list of (row, col) steps (not including *start*).
    Returns [] if no path exists.
    """
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score   = {start: 0}
    f_score   = {start: heuristic(start, goal)}

    while open_set:
        current = heapq.heappop(open_set)[1]

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        row, col = current
        for neighbor in _neighbors(row, col):
            r, c = neighbor
            if not warehouse.is_walkable(r, c):
                continue

            tentative_g = g_score[current] + 1
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor]   = tentative_g
                f_score[neighbor]   = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return []


# ──────────────────────────────────────────────────────────────────────
# Cooperative A* (avoids other robots' reserved cells)
# ──────────────────────────────────────────────────────────────────────

def astar_avoid(warehouse, start, goal, reserved_cells, own_id):
    """
    Like astar() but also treats cells reserved by robots other than
    *own_id* as impassable, so the planned path routes around them.

    Parameters
    ----------
    warehouse       : Warehouse object with is_walkable(r, c)
    start           : (row, col) current position of the robot
    goal            : (row, col) target cell
    reserved_cells  : dict  { (row, col) → robot_id }
                      snapshot of CollisionManager.reservations
    own_id          : int  robot_id of the planning robot (its own
                      reservations are NOT treated as obstacles)

    Returns a list of (row, col) steps (not including *start*), or []
    if no collision-free path exists.  The caller may fall back to plain
    astar() when this returns [].
    """
    # Build a fast lookup set of cells to avoid
    blocked = {cell for cell, rid in reserved_cells.items() if rid != own_id}

    # The goal cell itself is often reserved by no-one yet; even if it is
    # held by another robot we still allow it as a target (the reservation
    # will be re-checked at move time).  Remove it from blocked so A* can
    # reach it.
    blocked.discard(goal)

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score   = {start: 0}
    f_score   = {start: heuristic(start, goal)}

    while open_set:
        current = heapq.heappop(open_set)[1]

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        row, col = current
        for neighbor in _neighbors(row, col):
            r, c = neighbor
            if not warehouse.is_walkable(r, c):
                continue
            # Skip cells occupied by other robots
            if neighbor in blocked:
                continue

            tentative_g = g_score[current] + 1
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor]   = tentative_g
                f_score[neighbor]   = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    # No avoidance-path found – caller should fall back to plain astar()
    return []