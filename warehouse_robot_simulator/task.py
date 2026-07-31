"""
task.py – Task data class representing one pick-and-deliver job.

Lifecycle:
    PENDING → ASSIGNED → IN_PROGRESS → COMPLETED
"""

import time


class Task:
    _id_counter = 0

    def __init__(self, pickup_pos, delivery_pos, priority=1):
        Task._id_counter += 1
        self.task_id           = Task._id_counter
        self.pickup_pos        = pickup_pos    # (row, col)
        self.delivery_pos      = delivery_pos  # (row, col)
        self.priority          = priority      # higher = more urgent
        self.status            = "PENDING"     # PENDING | ASSIGNED | IN_PROGRESS | COMPLETED
        self.assigned_robot_id = None
        self.created_at        = time.time()
        self.completed_at      = None

    # ------------------------------------------------------------------
    # State transitions
    # ------------------------------------------------------------------

    def assign(self, robot_id):
        """Mark task as claimed by *robot_id*."""
        self.assigned_robot_id = robot_id
        self.status = "ASSIGNED"

    def start(self):
        """Robot has reached the pickup location."""
        self.status = "IN_PROGRESS"

    def complete(self):
        """Delivery confirmed."""
        self.status = "COMPLETED"
        self.completed_at = time.time()

    # ------------------------------------------------------------------
    # Properties
    # ------------------------------------------------------------------

    @property
    def delivery_time(self):
        """Wall-clock seconds from creation to completion, or None."""
        if self.completed_at is not None:
            return self.completed_at - self.created_at
        return None

    def __repr__(self):
        return (
            f"Task(id={self.task_id}, pk={self.pickup_pos}, "
            f"dz={self.delivery_pos}, status={self.status})"
        )
