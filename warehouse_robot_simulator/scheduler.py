"""
scheduler.py – Task-to-robot assignment dispatcher.

Current strategy: Nearest Robot First (Manhattan distance from robot
position to task pickup location).  The *strategy* parameter is reserved
for future algorithms (Hungarian, genetic, etc.).
"""

from utils import manhattan


class Scheduler:

    def __init__(self, strategy="nearest"):
        self.strategy = strategy

    def assign_tasks(self, idle_robots, pending_tasks, warehouse=None):
        """
        Match each pending task to the closest available idle robot.

        Parameters
        ----------
        idle_robots   : list[Robot]  – robots currently in IDLE state
        pending_tasks : list[Task]   – tasks sorted by priority (highest first)
        warehouse     : Warehouse    – reserved for path-based strategies

        Returns
        -------
        list of (Robot, Task) pairs – caller applies the assignments.
        """
        if not idle_robots or not pending_tasks:
            return []

        assignments      = []
        available_robots = list(idle_robots)

        for task in pending_tasks:
            if not available_robots:
                break

            best_robot = min(
                available_robots,
                key=lambda r: manhattan((r.row, r.col), task.pickup_pos),
            )
            assignments.append((best_robot, task))
            available_robots.remove(best_robot)

        return assignments
