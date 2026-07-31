"""
analytics.py – Real-time simulation metrics engine.

Aggregates per-robot statistics and computes fleet-level KPIs each tick.
"""

import time
from utils import format_time
from settings import FPS


class Analytics:

    def __init__(self):
        self._start_time = time.time()

        # Fleet KPIs (updated each tick)
        self.total_deliveries = 0
        self.total_distance   = 0
        self.wait_events      = 0      # cumulative ticks robots spent waiting
        self.throughput       = 0.0    # deliveries per minute
        self.utilization      = 0.0    # fraction of robots NOT idle  (0–1)
        self.avg_delivery_sec = 0.0    # average wall-clock delivery time (s)
        self.simulation_time  = 0.0    # elapsed wall-clock seconds

    # ------------------------------------------------------------------
    # Update
    # ------------------------------------------------------------------

    def update(self, robots, task_manager, tick):
        """
        Recompute all metrics.  Call once per simulation tick after
        robot_manager.update_all().
        """
        self.simulation_time  = time.time() - self._start_time
        self.total_deliveries = sum(r.deliveries          for r in robots)
        self.total_distance   = sum(r.distance_travelled  for r in robots)
        self.wait_events      = sum(r.waiting_time        for r in robots)

        n_active        = sum(1 for r in robots if r.state != "IDLE")
        self.utilization = n_active / len(robots) if robots else 0.0

        if self.simulation_time > 0:
            self.throughput = self.total_deliveries / (self.simulation_time / 60.0)

        self.avg_delivery_sec = task_manager.avg_delivery_time

    # ------------------------------------------------------------------
    # Formatting helpers
    # ------------------------------------------------------------------

    def format_sim_time(self):
        """Return elapsed time as a MM:SS string."""
        return format_time(self.simulation_time)

    def format_avg_delivery(self):
        """Return average delivery time as 'X.Xs' string."""
        return f"{self.avg_delivery_sec:.1f}s"
