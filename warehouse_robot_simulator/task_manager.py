"""
task_manager.py – Warehouse task queue and lifecycle management.

Responsibilities:
    • Generate tasks (random pickup, round-robin delivery zone)
    • Maintain pending / active / completed lists
    • Expose statistics (total completed, average delivery time)
"""

import random
from settings import *
from task import Task


class TaskManager:

    def __init__(self):
        self.pending_tasks   = []   # Tasks not yet assigned to a robot
        self.active_tasks    = []   # Tasks in progress
        self.completed_tasks = []   # Finished tasks

        self._delivery_idx = 0      # Round-robin index into DELIVERY_ZONES

    # ------------------------------------------------------------------
    # Task Generation
    # ------------------------------------------------------------------

    def generate_task(self, warehouse, priority=1):
        """
        Create and enqueue a new pick-and-deliver Task.
        Returns the Task object, or None if the queue is full or no
        valid pickup cell could be found.
        """
        if len(self.pending_tasks) >= MAX_TASKS_IN_QUEUE:
            return None

        pickup_pos = self._random_pickup(warehouse)
        if pickup_pos is None:
            return None

        delivery_pos = DELIVERY_ZONES[self._delivery_idx % len(DELIVERY_ZONES)]
        self._delivery_idx += 1

        task = Task(pickup_pos, delivery_pos, priority)
        self.pending_tasks.append(task)
        return task

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def assign_task(self, task, robot_id):
        """Move *task* from pending → active and record the robot assignment."""
        task.assign(robot_id)
        if task in self.pending_tasks:
            self.pending_tasks.remove(task)
        if task not in self.active_tasks:
            self.active_tasks.append(task)

    def start_task(self, task):
        """Called when the robot reaches the pickup location."""
        task.start()

    def mark_completed(self, task):
        """Called when the robot finishes the delivery."""
        task.complete()
        if task in self.active_tasks:
            self.active_tasks.remove(task)
        if task not in self.completed_tasks:
            self.completed_tasks.append(task)

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def get_pending_tasks(self):
        """Return unassigned tasks sorted by priority (highest first)."""
        return sorted(self.pending_tasks, key=lambda t: -t.priority)

    @property
    def total_completed(self):
        return len(self.completed_tasks)

    @property
    def avg_delivery_time(self):
        """Average wall-clock delivery time in seconds across all completed tasks."""
        times = [t.delivery_time for t in self.completed_tasks
                 if t.delivery_time is not None]
        return sum(times) / len(times) if times else 0.0

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _random_pickup(self, warehouse):
        """Find a random walkable cell that is not a delivery zone."""
        for _ in range(500):
            row = random.randint(0, ROWS - 1)
            col = random.randint(0, COLS - 1)
            if warehouse.is_walkable(row, col) and (row, col) not in DELIVERY_ZONES:
                return (row, col)
        return None
