"""
collision_manager.py – Cell-reservation-based collision avoidance.

Each robot claims the cell it is about to enter.  Before moving, a robot
checks whether the target cell is free.  Deadlock detection resolves mutual
head-on conflicts by asking the lower-id robot to replan.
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
    # Deadlock Detection
    # ------------------------------------------------------------------

    def detect_deadlocks(self, robots):
        """
        Identify robots caught in a mutual head-on deadlock (A wants B's
        cell and B wants A's cell simultaneously).

        Returns a list of robot_ids that should replan.  The lower-id robot
        in each conflicting pair is chosen to yield.
        """
        deadlocked = []
        robot_map  = {r.robot_id: r for r in robots}

        for robot in robots:
            if not robot.path:
                continue

            next_cell = robot.path[0]
            holder_id = self.reservations.get(next_cell)
            if holder_id is None or holder_id == robot.robot_id:
                continue

            holder = robot_map.get(holder_id)
            if holder is None or not holder.path:
                continue

            # Deadlock: holder's next step is our current cell
            if holder.path[0] == (robot.row, robot.col):
                if robot.robot_id < holder_id:
                    deadlocked.append(robot.robot_id)

        return deadlocked
