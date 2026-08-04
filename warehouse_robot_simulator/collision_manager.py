"""
collision_manager.py – Cell-reservation-based collision avoidance.

Each robot claims the cell it is about to enter.  Before moving, a robot
checks whether the target cell is free.  Deadlock detection resolves
multi-robot wait cycles by asking the highest-id robot in each cycle to
replan via an alternate (avoidance-aware) path.

Changes vs. original:
  • detect_deadlocks() now finds arbitrary-length wait cycles (not just
    head-on pairs) using a dependency-graph traversal.
  • get_reservations_snapshot() exposes a read-only copy of the current
    reservation table so the pathfinder can avoid occupied cells.
"""


class CollisionManager:

    def __init__(self):
        # (row, col) → robot_id  –  which robot currently owns each cell
        self.reservations: dict = {}

    # ------------------------------------------------------------------
    # Reservation API
    # ------------------------------------------------------------------

    def reserve(self, robot_id, cell):
        """
        Attempt to reserve *cell* for *robot_id*.
        Returns True on success, False if another robot already holds it.
        """
        if cell in self.reservations and self.reservations[cell] != robot_id:
            return False
        self.reservations[cell] = robot_id
        return True

    def reserve_start(self, robot_id, cell):
        """Unconditionally claim *cell* at spawn time."""
        self.reservations[cell] = robot_id

    def release(self, robot_id):
        """Free all cells currently held by *robot_id*."""
        to_del = [c for c, rid in self.reservations.items() if rid == robot_id]
        for c in to_del:
            del self.reservations[c]

    def is_reserved_by_other(self, robot_id, cell):
        """True if *cell* is held by a robot other than *robot_id*."""
        holder = self.reservations.get(cell)
        return holder is not None and holder != robot_id

    # ------------------------------------------------------------------
    # Snapshot for Cooperative Pathfinding
    # ------------------------------------------------------------------

    def get_reservations_snapshot(self):
        """
        Return a read-only copy of the current reservation table.
        Format:  { (row, col): robot_id, ... }
        Pass this to astar_avoid() so it can route around live robots.
        """
        return dict(self.reservations)

    # ------------------------------------------------------------------
    # Deadlock Detection  (cycle-based)
    # ------------------------------------------------------------------

    def detect_deadlocks(self, robots):
        """
        Identify all robots caught in wait cycles.

        A wait cycle exists when a chain of robots each want the cell
        currently held by the next robot in the chain, forming a loop.
        Examples:
            A → B → A          (original head-on case)
            A → B → C → A      (three-robot cycle)

        Algorithm:
            1. Build a directed graph: robot_id → robot_id_it_is_waiting_for
            2. Find all strongly-connected components (SCCs) of size ≥ 2
               using iterative DFS (Tarjan-style).
            3. For each SCC, return the robot with the *highest* id to
               replan — it will use astar_avoid() to find a detour.

        Returns a list of robot_ids that should replan.
        """
        # Build wait-for graph: robot_id → id of robot holding its next cell
        robot_map = {r.robot_id: r for r in robots}
        wait_for  = {}   # robot_id → robot_id

        for robot in robots:
            if not robot.path:
                continue
            next_cell = robot.path[0]
            holder_id = self.reservations.get(next_cell)
            if holder_id is None or holder_id == robot.robot_id:
                continue
            # This robot is blocked by holder_id
            wait_for[robot.robot_id] = holder_id

        if not wait_for:
            return []

        # Find cycles in wait_for using iterative path-following
        in_cycle  = set()
        visited   = set()

        for start_id in list(wait_for.keys()):
            if start_id in visited:
                continue
            # Walk the chain from start_id; detect a loop
            path    = []
            path_set = {}
            cur     = start_id
            while cur in wait_for and cur not in visited:
                if cur in path_set:
                    # Found a cycle – collect all members in the loop
                    cycle_start_idx = path_set[cur]
                    cycle_members   = path[cycle_start_idx:]
                    in_cycle.update(cycle_members)
                    break
                path_set[cur] = len(path)
                path.append(cur)
                cur = wait_for[cur]
            visited.update(path)

        if not in_cycle:
            return []

        # Group cycle members and pick one robot per cycle to replan.
        # Strategy: highest-id robot in each connected component yields.
        # We re-walk to group them, but for simplicity just return the
        # highest-id from the whole in_cycle set per connected component.
        components = []
        remaining  = set(in_cycle)

        while remaining:
            # BFS to collect one component
            comp  = set()
            queue = [next(iter(remaining))]
            while queue:
                node = queue.pop()
                if node in comp:
                    continue
                comp.add(node)
                # Follow forward edge
                nxt = wait_for.get(node)
                if nxt and nxt in remaining:
                    queue.append(nxt)
                # Follow back edge (who waits for node?)
                for rid, wid in wait_for.items():
                    if wid == node and rid in remaining:
                        queue.append(rid)
            remaining -= comp
            components.append(comp)

        deadlocked = []
        for comp in components:
            # The highest-id robot in the cycle yields and replans
            deadlocked.append(max(comp))

        return deadlocked
