"""
robot_manager.py – Fleet controller.

Owns all Robot instances and drives the per-tick state machine.
Path planning is centralised here so robots stay pure data/movement objects.

Key change: all replanning now uses astar_avoid() (cooperative A*) which
routes around cells currently reserved by other robots.  Plain astar() is
only used for the very first path assignment when idle robots get a task.
If astar_avoid() can find no detour (fully boxed in), it falls back to
plain astar() so the robot is never permanently stranded.
"""

import random
from settings import *
from robot import Robot
from pathfinding import astar, astar_avoid


class RobotManager:

    def __init__(self):
        self.robots = []

    # ------------------------------------------------------------------
    # Spawning
    # ------------------------------------------------------------------

    def spawn_robots(self, n, warehouse, collision_manager):
        """
        Place *n* robots at unique, walkable, non-delivery-zone positions
        and register their starting cell with the collision manager.
        """
        occupied = set(DELIVERY_ZONES)
        count    = 0
        attempts = 0

        while count < n and attempts < 2000:
            row = random.randint(0, ROWS - 1)
            col = random.randint(0, COLS - 1)
            if warehouse.is_walkable(row, col) and (row, col) not in occupied:
                robot = Robot(robot_id=count + 1, row=row, col=col)
                collision_manager.reserve_start(robot.robot_id, (row, col))
                self.robots.append(robot)
                occupied.add((row, col))
                count += 1
            attempts += 1

    # ------------------------------------------------------------------
    # Task Assignment
    # ------------------------------------------------------------------

    def assign_task(self, robot, task, warehouse):
        """
        Give *task* to *robot*: plan A* path to pickup and set state.
        Uses plain astar() for initial assignment (robots are usually
        spread out at this point).
        (task.assign() is already called by TaskManager before this.)
        """
        robot.task = task
        path = astar(warehouse, (robot.row, robot.col), task.pickup_pos)
        robot.set_path(path)
        robot.state = "MOVING_TO_PACKAGE"

    # ------------------------------------------------------------------
    # Cooperative Replanning Helper
    # ------------------------------------------------------------------

    def _replan_robot(self, robot, warehouse, collision_manager, goal):
        """
        Replan *robot*'s path toward *goal* using cooperative A*.
        Routes around all other robots' currently reserved cells.
        Falls back to plain A* if no avoidance path exists.
        Increments robot.replan_count for diagnostics.
        """
        snapshot = collision_manager.get_reservations_snapshot()
        new_path = astar_avoid(
            warehouse,
            (robot.row, robot.col),
            goal,
            snapshot,
            robot.robot_id,
        )
        # Fallback: no avoidance detour possible – use plain A* so the
        # robot can still make progress (move timing will handle collisions)
        if not new_path:
            new_path = astar(warehouse, (robot.row, robot.col), goal)

        robot.set_path(new_path)
        robot.replan_count += 1

    # ------------------------------------------------------------------
    # Simulation Update
    # ------------------------------------------------------------------

    def update_all(self, warehouse, collision_manager, task_manager):
        """
        Drive the state machine for every robot for one simulation tick.
        Also resolves detected deadlocks via cooperative path replanning.
        """
        for robot in self.robots:
            self._update_robot(robot, warehouse, collision_manager, task_manager)

        # Deadlock resolution – cycle-detected robots replan with avoidance
        deadlocked = collision_manager.detect_deadlocks(self.robots)
        for rid in deadlocked:
            robot = self.get_robot(rid)
            if robot is None or robot.task is None:
                continue
            if robot.state == "MOVING_TO_PACKAGE":
                self._replan_robot(robot, warehouse, collision_manager,
                                   robot.task.pickup_pos)
            elif robot.state == "MOVING_TO_DELIVERY":
                self._replan_robot(robot, warehouse, collision_manager,
                                   robot.task.delivery_pos)

    def _update_robot(self, robot, warehouse, collision_manager, task_manager):
        """Single-robot state machine update."""

        # ── IDLE ──────────────────────────────────────────────────────
        if robot.state == "IDLE":
            return

        # ── MOVING TO PACKAGE ──────────────────────────────────────────
        elif robot.state == "MOVING_TO_PACKAGE":
            robot.try_move(collision_manager)

            # Stuck? Replan cooperatively (avoids other robots)
            if robot.needs_replan() and robot.task:
                self._replan_robot(robot, warehouse, collision_manager,
                                   robot.task.pickup_pos)

            # No path remaining → check arrival
            if not robot.path:
                if robot.task and (robot.row, robot.col) == robot.task.pickup_pos:
                    # Arrived at pickup
                    robot.state           = "PICKING_UP"
                    robot._action_counter = 0
                    task_manager.start_task(robot.task)
                elif robot.task:
                    # Path exhausted but not at target – replan immediately
                    self._replan_robot(robot, warehouse, collision_manager,
                                       robot.task.pickup_pos)

        # ── PICKING UP ────────────────────────────────────────────────
        elif robot.state == "PICKING_UP":
            robot._action_counter += 1
            if robot._action_counter >= PICKUP_TICKS:
                robot.carrying = True
                if robot.task:
                    path = astar(warehouse,
                                 (robot.row, robot.col),
                                 robot.task.delivery_pos)
                    robot.set_path(path)
                robot.state = "MOVING_TO_DELIVERY"

        # ── MOVING TO DELIVERY ────────────────────────────────────────
        elif robot.state == "MOVING_TO_DELIVERY":
            robot.try_move(collision_manager)

            # Stuck? Replan cooperatively
            if robot.needs_replan() and robot.task:
                self._replan_robot(robot, warehouse, collision_manager,
                                   robot.task.delivery_pos)

            if not robot.path:
                if robot.task and (robot.row, robot.col) == robot.task.delivery_pos:
                    # Arrived at delivery zone
                    robot.state           = "DELIVERING"
                    robot._action_counter = 0
                elif robot.task:
                    self._replan_robot(robot, warehouse, collision_manager,
                                       robot.task.delivery_pos)

        # ── DELIVERING ────────────────────────────────────────────────
        elif robot.state == "DELIVERING":
            robot._action_counter += 1
            if robot._action_counter >= DELIVER_TICKS:
                robot.carrying   = False
                robot.deliveries += 1
                if robot.task:
                    task_manager.mark_completed(robot.task)
                    robot.task = None
                robot.state = "IDLE"
                collision_manager.release(robot.robot_id)

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def get_idle_robots(self):
        """Return all robots currently in IDLE state."""
        return [r for r in self.robots if r.state == "IDLE"]

    def get_robot(self, robot_id):
        """Return the Robot with the given id, or None."""
        for r in self.robots:
            if r.robot_id == robot_id:
                return r
        return None

    def draw_all(self, screen):
        """Draw every robot (delegates to Robot.draw)."""
        for robot in self.robots:
            robot.draw(screen)
